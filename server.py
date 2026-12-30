import json
import mimetypes
import re
import sqlite3
import unicodedata
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from novel_content import SEED_CHAPTERS


ROOT = Path(__file__).resolve().parent
DATABASE = ROOT / "literasi_kita.db"
PORT = 8000
MAX_REQUEST_BYTES = 2 * 1024 * 1024
COVER_STYLES = {
    "sky", "night", "sunset", "garden", "mystery", "island",
    "coffee", "rain", "dawn", "compass", "tea", "classic",
}

SEED_CATEGORIES = [
    ("romance", "Romansa", "♡"),
    ("fantasy", "Fantasi", "✦"),
    ("mystery", "Misteri", "⌕"),
    ("adventure", "Petualangan", "➤"),
    ("slice-of-life", "Kehidupan", "☼"),
    ("classic", "Klasik", "❧"),
]

SEED_BOOKS = [
    {
        "slug": "senja-di-kota-awan",
        "title": "Senja di Kota Awan",
        "author": "Nara Adiwijaya",
        "category": "romance",
        "description": "Dua orang asing, satu kota yang selalu terburu-buru, dan senja yang diam-diam memberi mereka waktu untuk saling mengenal.",
        "cover": "sky",
        "pages": 248,
        "year": 2024,
        "popular": 98,
        "excerpt": "Hujan berhenti tepat ketika kereta terakhir tiba. Di seberang peron, seseorang tersenyum seolah-olah kami sudah lama saling menunggu.",
    },
    {
        "slug": "peta-untuk-bintang-jatuh",
        "title": "Peta untuk Bintang Jatuh",
        "author": "Alya Prameswari",
        "category": "fantasy",
        "description": "Sebuah atlas tua membuka jalan ke negeri yang hanya muncul saat bintang jatuh. Tetapi tidak semua pintu ingin ditutup kembali.",
        "cover": "night",
        "pages": 316,
        "year": 2025,
        "popular": 96,
        "excerpt": "Bintang itu jatuh tanpa suara. Cahayanya menyentuh peta di pangkuanku, lalu garis-garis tinta mulai bergerak seperti sungai yang menemukan muaranya.",
    },
    {
        "slug": "surat-terakhir-bulan-juni",
        "title": "Surat Terakhir Bulan Juni",
        "author": "Raka Mahendra",
        "category": "romance",
        "description": "Sebuah kotak surat yang tak pernah terkirim membawa Kirana kembali ke musim panas dan janji yang belum sempat ditepati.",
        "cover": "sunset",
        "pages": 284,
        "year": 2023,
        "popular": 91,
        "excerpt": "Tulisan tangannya masih sama: sedikit miring ke kanan, seakan setiap kalimat sedang bergegas menuju seseorang.",
    },
    {
        "slug": "taman-rahasia-di-ujung-jalan",
        "title": "Taman Rahasia di Ujung Jalan",
        "author": "Mira Kusumawardani",
        "category": "slice-of-life",
        "description": "Di balik pagar tua, sebuah taman kecil menyimpan cerita warga yang belajar tumbuh bersama, satu musim demi satu musim.",
        "cover": "garden",
        "pages": 226,
        "year": 2024,
        "popular": 89,
        "excerpt": "Setiap pagi, Bu Sari menyiram bunga yang sama. Katanya, tanaman tidak butuh banyak alasan untuk tetap berharap.",
    },
    {
        "slug": "gema-dari-rumah-kaca",
        "title": "Gema dari Rumah Kaca",
        "author": "Dimas Arunika",
        "category": "mystery",
        "description": "Ketika jam tua di rumah kaca berdentang tiga belas kali, seorang penjaga arsip menemukan petunjuk tentang hilangnya sebuah keluarga.",
        "cover": "mystery",
        "pages": 302,
        "year": 2025,
        "popular": 95,
        "excerpt": "Dentang ketiga belas membuat semua burung di kebun terdiam. Di balik kaca berembun, ada jejak kaki yang mengarah ke dalam.",
    },
    {
        "slug": "pulau-yang-berpindah",
        "title": "Pulau yang Berpindah",
        "author": "Bima Satriya",
        "category": "adventure",
        "description": "Ekspedisi kecil mencari pulau yang tak pernah tercatat di peta berubah menjadi perjalanan untuk memahami arti pulang.",
        "cover": "island",
        "pages": 334,
        "year": 2024,
        "popular": 93,
        "excerpt": "Pagi itu kompas menunjuk ke laut, padahal pantai ada tepat di depan kami. Dari kejauhan, pulau itu bergerak perlahan.",
    },
    {
        "slug": "kedai-kopi-pukul-tujuh",
        "title": "Kedai Kopi Pukul Tujuh",
        "author": "Laras Wening",
        "category": "slice-of-life",
        "description": "Setiap meja di kedai kecil ini punya kisah. Setiap pagi, pemiliknya menyeduh kopi sekaligus kesempatan kedua.",
        "cover": "coffee",
        "pages": 214,
        "year": 2023,
        "popular": 87,
        "excerpt": "Pukul tujuh tepat, lonceng pintu berbunyi. Satu cangkir tanpa gula sudah menunggu seseorang yang belum pernah datang.",
    },
    {
        "slug": "arsip-hujan",
        "title": "Arsip Hujan",
        "author": "Tara Nirmala",
        "category": "fantasy",
        "description": "Di kota yang melupakan hujan, seorang penjaga perpustakaan menyimpan tetes-tetes terakhir dalam botol kaca.",
        "cover": "rain",
        "pages": 278,
        "year": 2025,
        "popular": 90,
        "excerpt": "Botol paling kecil berisi hujan hari pertama. Saat kubuka tutupnya, aroma tanah basah memenuhi ruangan yang telah lama kering.",
    },
    {
        "slug": "lima-menit-sebelum-pagi",
        "title": "Lima Menit Sebelum Pagi",
        "author": "Fajar Ananta",
        "category": "mystery",
        "description": "Sebuah pesan suara selalu masuk pukul 04.55, tepat lima menit sebelum kejadian yang belum terjadi.",
        "cover": "dawn",
        "pages": 290,
        "year": 2024,
        "popular": 92,
        "excerpt": "Pesan berikutnya hanya berisi napas panjang dan namaku. Untuk pertama kalinya, aku takut pada matahari terbit.",
    },
    {
        "slug": "kompas-di-saku-kakek",
        "title": "Kompas di Saku Kakek",
        "author": "Reno Baskara",
        "category": "adventure",
        "description": "Kompas peninggalan kakek membawa dua bersaudara menyusuri jalur lama dan menemukan keluarga yang tak pernah mereka kenal.",
        "cover": "compass",
        "pages": 260,
        "year": 2022,
        "popular": 85,
        "excerpt": "Jarumnya tak menunjuk utara. Ia menunjuk ke arah hutan, lalu bergetar kecil seperti seseorang yang tak sabar mengajak pergi.",
    },
    {
        "slug": "surat-dari-kebun-teh",
        "title": "Surat dari Kebun Teh",
        "author": "Keisha Amalia",
        "category": "romance",
        "description": "Pulang ke desa untuk sementara, Alin justru menemukan surat-surat lama dan alasan baru untuk menetap.",
        "cover": "tea",
        "pages": 236,
        "year": 2023,
        "popular": 88,
        "excerpt": "Kabut turun di antara pucuk teh. Di tanganku, surat yang tak pernah kubuka terasa lebih berat dari koper.",
    },
    {
        "slug": "kisah-kecil-di-kota-lama",
        "title": "Kisah Kecil di Kota Lama",
        "author": "Sena Purnama",
        "category": "classic",
        "description": "Potret hangat tentang persahabatan, perubahan zaman, dan sebuah toko buku yang menolak dilupakan.",
        "cover": "classic",
        "pages": 252,
        "year": 2021,
        "popular": 86,
        "excerpt": "Papan nama toko itu sudah pudar, tetapi lonceng pintunya masih menyambut setiap pengunjung dengan suara yang sama.",
    },
    {
        "slug": "nada-di-stasiun-utara",
        "title": "Nada di Stasiun Utara",
        "author": "Sinta Pratiwi",
        "category": "romance",
        "description": "Seorang pemain biola dan petugas stasiun bertukar lagu pendek setiap pagi, sampai jadwal kereta mengancam pertemuan mereka.",
        "cover": "sky",
        "pages": 3,
        "year": 2025,
        "popular": 89,
        "excerpt": "Setiap pukul enam, nada yang sama terdengar dari peron utara, menyelinap di antara pengumuman keberangkatan.",
    },
    {
        "slug": "rumah-yang-kita-janjikan",
        "title": "Rumah yang Kita Janjikan",
        "author": "Galih Permana",
        "category": "romance",
        "description": "Dua sahabat lama kembali ke desa pesisir untuk memperbaiki rumah singgah dan memutuskan arti janji yang pernah mereka buat.",
        "cover": "sunset",
        "pages": 3,
        "year": 2024,
        "popular": 84,
        "excerpt": "Rumah itu masih berdiri miring ke laut, menunggu dua orang yang pernah berjanji akan memperbaikinya bersama.",
    },
    {
        "slug": "perpustakaan-di-bawah-laut",
        "title": "Perpustakaan di Bawah Laut",
        "author": "Niskala Putri",
        "category": "fantasy",
        "description": "Penyelam muda menemukan perpustakaan di dasar teluk, tempat buku-buku menyimpan ingatan yang hampir dilupakan manusia.",
        "cover": "night",
        "pages": 3,
        "year": 2026,
        "popular": 94,
        "excerpt": "Di dasar laut, sebuah pintu berwarna hijau membuka ke ruang baca yang lampunya menyala tanpa api.",
    },
    {
        "slug": "penjaga-jam-keempat",
        "title": "Penjaga Jam Keempat",
        "author": "Iqbal Nararya",
        "category": "fantasy",
        "description": "Saat jam kota berhenti setiap pukul empat, penjaga barunya menemukan celah waktu yang menyimpan satu hari yang hilang.",
        "cover": "compass",
        "pages": 3,
        "year": 2025,
        "popular": 88,
        "excerpt": "Jarum jam bergerak mundur satu menit, lalu seluruh kota menahan napas di antara dentang keempat.",
    },
    {
        "slug": "jejak-di-ruang-dua-belas",
        "title": "Jejak di Ruang Dua Belas",
        "author": "Gita Anindya",
        "category": "mystery",
        "description": "Di museum yang tutup tengah malam, seorang kurator mencari tahu mengapa jejak kaki baru selalu berakhir di ruang pamer kosong.",
        "cover": "mystery",
        "pages": 3,
        "year": 2025,
        "popular": 90,
        "excerpt": "Ruang dua belas terkunci dari dalam, tetapi jejak tanah basah muncul lagi di lantai yang baru saja dipel.",
    },
    {
        "slug": "tamu-dari-lantai-tiga",
        "title": "Tamu dari Lantai Tiga",
        "author": "Tama Banyu",
        "category": "mystery",
        "description": "Penghuni rumah kos menyelidiki suara langkah dari lantai tiga, padahal bangunan itu hanya memiliki dua lantai.",
        "cover": "dawn",
        "pages": 3,
        "year": 2024,
        "popular": 86,
        "excerpt": "Setiap malam, langkah kaki menaiki tangga berhenti tepat di atas kamar Rendi, di tempat yang seharusnya hanya atap.",
    },
    {
        "slug": "ekspedisi-rimba-kaca",
        "title": "Ekspedisi Rimba Kaca",
        "author": "Galang Rasyid",
        "category": "adventure",
        "description": "Tiga sahabat menyusuri hutan yang pepohonannya bening seperti kaca demi menemukan sungai yang menghilang dari peta.",
        "cover": "island",
        "pages": 3,
        "year": 2026,
        "popular": 92,
        "excerpt": "Hutan itu memantulkan wajah kami dari segala arah, tetapi satu bayangan berjalan ke arah yang berbeda.",
    },
    {
        "slug": "laut-di-balik-puncak",
        "title": "Laut di Balik Puncak",
        "author": "Melati Aruna",
        "category": "adventure",
        "description": "Pendaki pemula mengikuti aliran air ke puncak gunung dan menemukan pantai tersembunyi di balik awan.",
        "cover": "compass",
        "pages": 3,
        "year": 2025,
        "popular": 87,
        "excerpt": "Di atas puncak, suara ombak terdengar jelas, meski lembah di bawah kami jauh dari garis pantai.",
    },
    {
        "slug": "bunga-di-meja-empat",
        "title": "Bunga di Meja Empat",
        "author": "Naya Pertiwi",
        "category": "slice-of-life",
        "description": "Kebiasaan meninggalkan bunga di sebuah warung makan mempertemukan para pelanggan yang sedang menghadapi perubahan.",
        "cover": "garden",
        "pages": 3,
        "year": 2025,
        "popular": 90,
        "excerpt": "Bunga kecil di meja empat berganti setiap Senin, meski tak seorang pun tahu siapa yang meletakkannya.",
    },
    {
        "slug": "hari-hari-di-halte-biru",
        "title": "Hari-Hari di Halte Biru",
        "author": "Rio Adikara",
        "category": "slice-of-life",
        "description": "Penumpang yang sama bertemu di halte biru setiap pagi dan perlahan membentuk keluarga kecil di tengah kota.",
        "cover": "sky",
        "pages": 3,
        "year": 2024,
        "popular": 85,
        "excerpt": "Kami tidak pernah janjian, tetapi selalu tahu siapa yang akan datang membawa payung cadangan.",
    },
    {
        "slug": "jendela-nomor-tujuh",
        "title": "Jendela Nomor Tujuh",
        "author": "Sari Mulya",
        "category": "classic",
        "description": "Dari jendela sebuah rumah tua, seorang anak menyaksikan perubahan kampung dan belajar menjaga kenangan tanpa menolak masa depan.",
        "cover": "classic",
        "pages": 3,
        "year": 2023,
        "popular": 88,
        "excerpt": "Jendela nomor tujuh selalu terbuka sedikit, cukup untuk membiarkan suara kampung masuk ke kamar.",
    },
    {
        "slug": "pasar-pagi-di-jalan-merdeka",
        "title": "Pasar Pagi di Jalan Merdeka",
        "author": "Dewa Kurniawan",
        "category": "classic",
        "description": "Para pedagang pasar lama bersatu mempertahankan tempat berdagang sambil menyiapkan ruang yang lebih baik untuk generasi berikutnya.",
        "cover": "tea",
        "pages": 3,
        "year": 2022,
        "popular": 83,
        "excerpt": "Sebelum matahari muncul, Jalan Merdeka sudah dipenuhi suara timbangan, sapaan, dan kabar dari semalam.",
    },
]


def connect():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    with connect() as db:
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS categories (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                icon TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT NOT NULL UNIQUE,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                category_id TEXT NOT NULL REFERENCES categories(id),
                description TEXT NOT NULL,
                cover TEXT NOT NULL,
                pages INTEGER NOT NULL,
                year INTEGER NOT NULL,
                popularity INTEGER NOT NULL DEFAULT 0,
                excerpt TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS chapters (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL REFERENCES books(id) ON DELETE CASCADE,
                chapter_number INTEGER NOT NULL,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                UNIQUE(book_id, chapter_number)
            );
            CREATE TABLE IF NOT EXISTS shelves (
                book_id INTEGER PRIMARY KEY REFERENCES books(id) ON DELETE CASCADE,
                added_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS reading_history (
                book_id INTEGER PRIMARY KEY REFERENCES books(id) ON DELETE CASCADE,
                last_read TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                read_count INTEGER NOT NULL DEFAULT 1
            );
            """
        )
        db.executemany(
            "INSERT OR IGNORE INTO categories (id, name, icon) VALUES (?, ?, ?)",
            SEED_CATEGORIES,
        )
        for book in SEED_BOOKS:
            db.execute(
                """
                INSERT OR IGNORE INTO books
                (slug, title, author, category_id, description, cover, pages, year, popularity, excerpt)
                VALUES (:slug, :title, :author, :category, :description, :cover, :pages, :year, :popular, :excerpt)
                """,
                book,
            )
            book_id = db.execute(
                "SELECT id FROM books WHERE slug = ?", (book["slug"],)
            ).fetchone()["id"]
            for number, (title, content) in enumerate(
                SEED_CHAPTERS[book["slug"]], start=1
            ):
                db.execute(
                    """
                    INSERT OR IGNORE INTO chapters (book_id, chapter_number, title, content)
                    VALUES (?, ?, ?, ?)
                    """,
                    (book_id, number, title, content),
                )
            total_words = sum(
                len(re.findall(r"\w+", content, flags=re.UNICODE))
                for _, content in SEED_CHAPTERS[book["slug"]]
            )
            db.execute(
                "UPDATE books SET pages = ? WHERE id = ?",
                (max(1, (total_words + 249) // 250), book_id),
            )


def parse_chapters(text):
    matches = list(re.finditer(r"(?m)^#BAB:\s*(.+?)\s*$", text))
    if not matches:
        return [("Naskah Lengkap", text.strip())]
    chapters = []
    if text[:matches[0].start()].strip():
        chapters.append(("Pembuka", text[:matches[0].start()].strip()))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        content = text[match.end():end].strip()
        if not content:
            raise ValueError("Setiap judul bab harus diikuti isi bab.")
        chapters.append((match.group(1).strip(), content))
    return chapters


def book_query():
    return """
        SELECT b.id, b.slug, b.title, b.author, b.category_id AS category,
               c.name AS category_name, b.description, b.cover, b.pages,
               b.year, b.popularity, b.excerpt,
               (SELECT COUNT(*) FROM chapters ch WHERE ch.book_id = b.id) AS chapters_count,
               EXISTS(SELECT 1 FROM shelves s WHERE s.book_id = b.id) AS saved
        FROM books b JOIN categories c ON c.id = b.category_id
    """


class Handler(BaseHTTPRequestHandler):
    def send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length > MAX_REQUEST_BYTES:
            raise ValueError("Permintaan terlalu besar.")
        return json.loads(self.rfile.read(length) or b"{}")

    def do_GET(self):
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        if parsed.path.startswith("/api/"):
            self.handle_api_get(parsed.path, query)
            return
        self.serve_static(parsed.path)

    def do_POST(self):
        parsed = urlparse(self.path)
        if not parsed.path.startswith("/api/"):
            self.send_json({"error": "Endpoint tidak ditemukan."}, 404)
            return
        try:
            payload = self.read_json()
            if not isinstance(payload, dict):
                raise ValueError("Format data permintaan tidak valid.")
            self.handle_api_post(parsed.path, payload)
        except (ValueError, json.JSONDecodeError) as error:
            self.send_json({"error": str(error) or "Data permintaan tidak valid."}, 400)
        except sqlite3.Error:
            self.send_json({"error": "Database gagal memproses permintaan."}, 500)

    def handle_api_get(self, path, query):
        with connect() as db:
            if path == "/api/categories":
                rows = db.execute(
                    "SELECT id, name, icon FROM categories ORDER BY name"
                ).fetchall()
                self.send_json([dict(row) for row in rows])
                return

            if path == "/api/books":
                sql = book_query()
                conditions = []
                values = []
                category = query.get("category", ["all"])[0]
                term = query.get("q", [""])[0].strip()
                if category and category != "all":
                    conditions.append("b.category_id = ?")
                    values.append(category)
                if term:
                    conditions.append("(b.title LIKE ? OR b.author LIKE ? OR b.description LIKE ?)")
                    values.extend(["%" + term + "%"] * 3)
                if conditions:
                    sql += " WHERE " + " AND ".join(conditions)
                order = query.get("sort", ["popular"])[0]
                if order == "newest":
                    sql += " ORDER BY b.year DESC, b.id DESC"
                elif order == "title":
                    sql += " ORDER BY b.title COLLATE NOCASE"
                else:
                    sql += " ORDER BY b.popularity DESC, b.id"
                self.send_json([dict(row) for row in db.execute(sql, values).fetchall()])
                return

            if path == "/api/shelf":
                rows = db.execute(
                    book_query()
                    + " JOIN shelves s ON s.book_id = b.id ORDER BY s.added_at DESC"
                ).fetchall()
                self.send_json([dict(row) for row in rows])
                return

            if path == "/api/history":
                rows = db.execute(
                    book_query()
                    + " JOIN reading_history h ON h.book_id = b.id ORDER BY h.last_read DESC"
                ).fetchall()
                self.send_json([dict(row) for row in rows])
                return

            if path.startswith("/api/books/") and path.endswith("/chapters"):
                slug = unquote(path[len("/api/books/"):-len("/chapters")].rstrip("/"))
                rows = db.execute(
                    """
                    SELECT ch.chapter_number, ch.title, ch.content
                    FROM chapters ch JOIN books b ON b.id = ch.book_id
                    WHERE b.slug = ? ORDER BY ch.chapter_number
                    """,
                    (slug,),
                ).fetchall()
                if rows:
                    self.send_json([dict(row) for row in rows])
                else:
                    book_exists = db.execute(
                        "SELECT 1 FROM books WHERE slug = ?", (slug,)
                    ).fetchone()
                    message = "Novel belum memiliki naskah." if book_exists else "Novel tidak ditemukan."
                    self.send_json({"error": message}, 404)
                return

            if path.startswith("/api/books/"):
                slug = unquote(path[len("/api/books/"):])
                row = db.execute(book_query() + " WHERE b.slug = ?", (slug,)).fetchone()
                if row:
                    self.send_json(dict(row))
                else:
                    self.send_json({"error": "Novel tidak ditemukan."}, 404)
                return

        self.send_json({"error": "Endpoint tidak ditemukan."}, 404)

    def handle_api_post(self, path, payload):
        if path == "/api/books":
            fields = (
                payload.get("title", ""),
                payload.get("author", ""),
                payload.get("category", ""),
                payload.get("description", ""),
                payload.get("cover", ""),
                payload.get("content", ""),
            )
            if not all(isinstance(value, str) for value in fields):
                self.send_json({"error": "Semua kolom harus berupa teks."}, 400)
                return
            title, author, category, description, cover, manuscript = (
                value.strip() for value in fields
            )
            if not title or not author or not category or not description or not manuscript:
                self.send_json({"error": "Judul, penulis, kategori, deskripsi, dan isi novel wajib diisi."}, 400)
                return
            if len(title) > 120 or len(author) > 100 or len(description) > 1000:
                self.send_json({"error": "Judul, penulis, atau deskripsi melebihi batas karakter."}, 400)
                return
            if cover not in COVER_STYLES:
                self.send_json({"error": "Pilihan desain sampul tidak valid."}, 400)
                return
            chapters = parse_chapters(manuscript)
            if len(chapters) > 100:
                self.send_json({"error": "Novel tidak boleh memiliki lebih dari 100 bab."}, 400)
                return
            slug_base = re.sub(
                r"-+", "-",
                re.sub(
                    r"[^a-z0-9]+", "-",
                    unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii").lower(),
                ),
            ).strip("-") or "novel-baru"
            excerpt = next((line.strip() for line in manuscript.splitlines() if line.strip()), manuscript)[:280]
            word_count = len(re.findall(r"\w+", manuscript, flags=re.UNICODE))
            pages = max(1, (word_count + 249) // 250)
            with connect() as db:
                category_exists = db.execute(
                    "SELECT 1 FROM categories WHERE id = ?", (category,)
                ).fetchone()
                if not category_exists:
                    self.send_json({"error": "Kategori yang dipilih tidak tersedia."}, 400)
                    return
                slug = slug_base
                suffix = 2
                while db.execute("SELECT 1 FROM books WHERE slug = ?", (slug,)).fetchone():
                    slug = "%s-%d" % (slug_base, suffix)
                    suffix += 1
                cursor = db.execute(
                    """
                    INSERT INTO books
                    (slug, title, author, category_id, description, cover, pages, year, popularity, excerpt)
                    VALUES (?, ?, ?, ?, ?, ?, ?, strftime('%Y', 'now'), 0, ?)
                    """,
                    (slug, title, author, category, description, cover, pages, excerpt),
                )
                book_id = cursor.lastrowid
                db.executemany(
                    """
                    INSERT INTO chapters (book_id, chapter_number, title, content)
                    VALUES (?, ?, ?, ?)
                    """,
                    [(book_id, index, chapter_title, content)
                     for index, (chapter_title, content) in enumerate(chapters, start=1)],
                )
                book = db.execute(book_query() + " WHERE b.id = ?", (book_id,)).fetchone()
                self.send_json(dict(book), 201)
            return

        if path.startswith("/api/shelf/"):
            try:
                book_id = int(path.rsplit("/", 1)[1])
            except ValueError:
                self.send_json({"error": "ID novel tidak valid."}, 400)
                return
            with connect() as db:
                exists = db.execute("SELECT 1 FROM books WHERE id = ?", (book_id,)).fetchone()
                if not exists:
                    self.send_json({"error": "Novel tidak ditemukan."}, 404)
                    return
                saved = bool(payload.get("saved"))
                if saved:
                    db.execute("INSERT OR IGNORE INTO shelves (book_id) VALUES (?)", (book_id,))
                else:
                    db.execute("DELETE FROM shelves WHERE book_id = ?", (book_id,))
                self.send_json({"saved": saved})
            return

        if path.startswith("/api/history/"):
            try:
                book_id = int(path.rsplit("/", 1)[1])
            except ValueError:
                self.send_json({"error": "ID novel tidak valid."}, 400)
                return
            with connect() as db:
                exists = db.execute("SELECT 1 FROM books WHERE id = ?", (book_id,)).fetchone()
                if not exists:
                    self.send_json({"error": "Novel tidak ditemukan."}, 404)
                    return
                db.execute(
                    """
                    INSERT INTO reading_history (book_id) VALUES (?)
                    ON CONFLICT(book_id) DO UPDATE SET
                    last_read = CURRENT_TIMESTAMP, read_count = read_count + 1
                    """,
                    (book_id,),
                )
                self.send_json({"recorded": True})
            return

        self.send_json({"error": "Endpoint tidak ditemukan."}, 404)

    def serve_static(self, requested_path):
        path = unquote(requested_path)
        if path == "/":
            path = "/index.html"
        resolved = (ROOT / path.lstrip("/")).resolve()
        if ROOT not in resolved.parents and resolved != ROOT:
            self.send_error(403)
            return
        if not resolved.is_file():
            self.send_error(404)
            return
        content = resolved.read_bytes()
        content_type = mimetypes.guess_type(str(resolved))[0] or "application/octet-stream"
        if content_type.startswith("text/") or content_type in ("application/javascript", "application/json"):
            content_type += "; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    initialize_database()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print("Literasi Kita aktif di http://127.0.0.1:%s" % PORT)
    print("Database SQLite: %s" % DATABASE)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
        server.server_close()
