# Literasi Kita

Website katalog novel dengan frontend statis dan API Python.

## Menjalankan secara lokal

1. Pastikan Python 3 sudah terpasang.
2. Dari folder proyek, jalankan `python server.py`.
3. Buka `http://127.0.0.1:8000` di browser.

Database `literasi_kita.db` berisi 24 cerita dan naskah babnya. Server lokal membuat tabel yang diperlukan saat pertama kali dijalankan. Gunakan **Tambah Novel** untuk menambah novel beserta naskah; pisahkan bab dengan baris `#BAB: Judul Bab`. Nama profil disimpan di browser perangkat ini.

## Deploy ke Vercel

Konfigurasi `vercel.json` mengarahkan seluruh `/api/...` ke fungsi Python di `api/index.py` dan menyertakan `literasi_kita.db` ke deployment. Setelah perubahan di-push ke GitHub, deploy ulang project Vercel. Endpoint API memakai database tersebut untuk menampilkan katalog, kategori, dan isi bab novel.

Database SQLite yang dibundel hanya-baca di Vercel. Karena itu, menambah novel dan menyimpan rak/riwayat tidak dapat disimpan secara persisten pada deployment ini. Fitur penulisan tersebut memerlukan database cloud persisten yang dikonfigurasi untuk Vercel.
