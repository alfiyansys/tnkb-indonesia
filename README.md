# Cek Plat Nomor — Daerah Mana?

Lookup kota/kabupaten dari plat nomor kendaraan Indonesia (TNKB). Data
bersumber dari `dataplat.csv` — bukan hardcode — jadi kalau CSV berubah,
tool di bawah ikut berubah.

## Cara pakai

### Web (GitHub Pages)

Halaman `index.html` adalah satu form di tengah layar: ketik platnya,
nama kota/kabupatennya langsung muncul di bawahnya secara realtime.

- Spasi otomatis: ketik `W1234XYZ` langsung tampil `W 1234 XYZ`;
  spasi yang diketik manual dinormalisasi ke posisi standar
  (setelah kode depan dan setelah angka).
- Juga menerima query `?plat=`, mis. `?plat=W1111NDU`.

Halaman ini siap dideploy sebagai GitHub Pages dari branch `main`
(file statis, tanpa build step; `.nojekyll` sudah ada). Aktifkan sekali
di repo: **Settings → Pages → Deploy from a branch → branch `main`,
folder `/ (root)`**.

Cara menjalankannya lokal:

```bash
python3 -m http.server 8000
# lalu buka http://localhost:8000/
```

### CLI

```bash
python3 lookup.py "W 1111 NDU"
python3 lookup.py "AD 9478 XT"
python3 lookup.py W1968DZ
# tanpa argumen: baca stdin, satu plat per baris
echo "W 1111 NDU" | python3 lookup.py
# CSV lain (default: dataplat.csv di samping skrip)
python3 lookup.py --csv dataplat.csv "W 1111 NDU"
```

## Data

`dataplat.csv` — kolom: `Kota, Kode Huruf Depan, Kode Huruf Belakang,
Keterangan`. Pola token mengikuti tabel TNKB golongan roda dua di
Wikipedia (Peraturan Kapolri No. 7 Tahun 2021):

- `A*` / `A**` — huruf **pertama** seri belakang yang menentukan wilayah
- `*A` / `**A` — huruf **terakhir** seri belakang yang menentukan
- `XA-XJ` / `XK-XZ` — rentang seri
- `-*` — apa adanya dari sumber (= belum dialokasikan)

Jumlah bintang hanya penanda panjang seri menurut golongannya, bukan
syarat mutlak — wilayah ditentukan huruf kuncinya (pertama/terakhir
sesuai pola token). Repo ini tidak memisah golongan roda dua/empat.

**Verify before claim:** jangan mengklaim asal plat dari ingatan —
cocokkan ke `dataplat.csv`, lalu ke tabel TNKB di Wikipedia. Bila sumber
berbeda (mis. batas huruf pada suatu kode), sebutkan perbedaannya. Plat
uji nyata disimpan di luar repo, tidak pernah ditulis di repo.

---

### How to contribute

- Gunakan Google Spreadsheets
- Import-export csv

Kontributor: aturan kerja lengkap ada di [`AGENTS.md`](AGENTS.md).

[Contributors](https://github.com/alfiyansys/tnkb-indonesia/graphs/contributors)

## Lisensi

[GNU GPL v2](LICENSE)
