import json
import sqlite3
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, unquote, urlparse

from server import book_query, connect


class handler(BaseHTTPRequestHandler):
    def send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def api_path_and_query(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        route = params.pop("route", [""])[0].strip("/")
        return "/" + route, params

    def do_GET(self):
        path, query = self.api_path_and_query()
        try:
            with connect() as db:
                if path == "/categories":
                    rows = db.execute(
                        "SELECT id, name, icon FROM categories ORDER BY name"
                    ).fetchall()
                    self.send_json([dict(row) for row in rows])
                    return

                if path == "/books":
                    sql = book_query()
                    conditions = []
                    values = []
                    category = query.get("category", ["all"])[0]
                    term = query.get("q", [""])[0].strip()
                    if category and category != "all":
                        conditions.append("b.category_id = ?")
                        values.append(category)
                    if term:
                        conditions.append(
                            "(b.title LIKE ? OR b.author LIKE ? OR b.description LIKE ?)"
                        )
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
                    rows = db.execute(sql, values).fetchall()
                    self.send_json([dict(row) for row in rows])
                    return

                if path == "/shelf":
                    rows = db.execute(
                        book_query()
                        + " JOIN shelves s ON s.book_id = b.id ORDER BY s.added_at DESC"
                    ).fetchall()
                    self.send_json([dict(row) for row in rows])
                    return

                if path == "/history":
                    rows = db.execute(
                        book_query()
                        + " JOIN reading_history h ON h.book_id = b.id ORDER BY h.last_read DESC"
                    ).fetchall()
                    self.send_json([dict(row) for row in rows])
                    return

                if path.startswith("/books/") and path.endswith("/chapters"):
                    slug = unquote(path[len("/books/"):-len("/chapters")].rstrip("/"))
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
                        exists = db.execute(
                            "SELECT 1 FROM books WHERE slug = ?", (slug,)
                        ).fetchone()
                        message = (
                            "Novel belum memiliki naskah."
                            if exists
                            else "Novel tidak ditemukan."
                        )
                        self.send_json({"error": message}, 404)
                    return

                if path.startswith("/books/"):
                    slug = unquote(path[len("/books/"):])
                    row = db.execute(
                        book_query() + " WHERE b.slug = ?", (slug,)
                    ).fetchone()
                    if row:
                        self.send_json(dict(row))
                    else:
                        self.send_json({"error": "Novel tidak ditemukan."}, 404)
                    return

            self.send_json({"error": "Endpoint tidak ditemukan."}, 404)
        except sqlite3.Error:
            self.send_json({"error": "Database SQLite tidak dapat dibaca."}, 500)

    def do_POST(self):
        self.send_json(
            {
                "error": (
                    "Database SQLite yang disertakan di Vercel hanya-baca. "
                    "Fitur simpan memerlukan database cloud persisten."
                )
            },
            503,
        )

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))
