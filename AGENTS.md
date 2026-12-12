# AGENTS.md — Plat-Nomor-Indonesia

Panduan kerja untuk agent yang mengerjakan repo ini. Pola kerja di bawah adalah
kesepakatan Bos (alfiyan) dengan garbis@INVIS dan terbukti di sesi pengerjaan
`dataplat.csv` — ikuti apa adanya, jangan improvisasi diam-diam.

## Tujuan repo

`dataplat.csv` = data kode plat nomor Indonesia: `Kota, Kode Huruf Depan,
Kode Huruf Belakang, Keterangan`.

- Sumber pola kode belakang: tabel TNKB **golongan roda dua** di Wikipedia
  *Tanda Nomor Kendaraan Bermotor Indonesia* (Peraturan Kapolri No. 7 Tahun
  2021). Ambil wikitext via MediaWiki API, parse per kode, jangan salin dari
  artikel blog.
- Format token mengikuti wiki: `A*` / `A**` (huruf pertama menentukan),
  `*A` / `**A` (huruf terakhir menentukan), `XA-XJ` / `XK-XZ` (rentang), dan
  `-*` apa adanya bila wiki menulis begitu (= belum dialokasikan).

## Aturan main (dari Bos)

1. **Verify before claim.** Jangan klaim asal plat / isi CSV dari ingatan.
   Cek dulu: baca `dataplat.csv` yang ada, lalu cocokkan ke sumber (wiki TNKB).
   Kalau sumber beda-beda (mis. batas huruf `N*` di M, atau roda-dua vs
   roda-empat), sebutkan perbedaannya, jangan dipilihkan sepihak.
2. **Uji dengan plat nyata sebelum commit.** Setiap perubahan pola WAJIB
   diuji dengan plat-plat nyata (contoh dari lapangan) sebelum commit.
   Daftar plat ujinya **tidak ditulis di repo** — simpan di luar repo
   (catatan lokal / uteke), jangan di-commit.
3. **Huruf penentu beda per wilayah.** Jawa Timur (mis. W, M, N): huruf
   **pertama** seri belakang. Jawa Tengah (mis. AD, G, H, K, R, AA):
   huruf **terakhir**. Token `*`/`**` itu penanda panjang seri per golongan
   (roda dua vs roda empat), **bukan** syarat mutlak — wilayah ditentukan
   huruf kuncinya. Repo ini tidak memisah golongan roda dua/empat.
4. **Jangan karang yang tidak ada di sumber.** Kalau wiki belum membagi seri
   (mis. `-*`, atau daerah yang belum ada di tabel), tulis apa adanya +
   keterangan. Jangan isi dari tebakan / pola tetangga.
5. **Nama kota/kabupaten generik harus dibatasi.** Bila CSV memakai nama
   generik (Malang, Pasuruan, Bekasi, Bandung, Bogor, dst.) sedangkan sumber
   memisah Kota vs Kabupaten, pilih varian yang dimaksud dan tulis di
   `Keterangan` (mis. `Kota Malang`). Bila Kota dan Kabupaten sama-sama ada
   sebagai baris berbeda (Kota Sorong vs Kabupaten Sorong, Kota Solok vs
   Solok), bedakan namanya — jangan dilebur, jangan diduplikat.
6. **Baris provinsi/pulau lama** (Banten, Bali, Maluku, Pulau Lombok, dst.)
   diisi **gabungan** seri wilayahnya + keterangan provinsi/pulau. Overlap
   dengan baris kabupaten/kota di bawahnya memang disengaja.
7. **Kode pindahan.** Daerah bisa pindah kode depan (Mimika/Paniai: PA→PT,
   Merauke: PA→PS). Ikuti kode terkini di sumber, tulis keterangan
   `(sebelumnya PA)`. Jangan biarkan baris lama kosong tanpa penjelasan.

## Alur kerja git

- **Branch basis:** `dev` (jangan langsung commit ke `main`; `main` digabung
  via merge/PR seperti sebelumnya).
- **Branch fitur:** buat feature branch dari `dev` untuk setiap pekerjaan
  (mis. `feat/kode-belakang-sumatra`, `docs/agents-dev-workflow`), lalu
  merge kembali ke `dev`. Jangan mengembangkan fitur langsung di `dev`
  atau `main`.
- **Identitas committer:** per kontributor — setiap orang memakai
  `user.name`/`user.email` git-nya sendiri. Repo ini terbuka untuk
  contributor lain; jangan memaksa satu identitas untuk semua commit.
  Pastikan saja identitas yang ter-push bukan default hostname
  (mis. `alfiyan@invis.hs.ian`) — set di config lokal repo masing-masing
  (`git config user.name/user.email`).
- **Commit granular.** Satu commit per kelompok kode depan / perubahan
  bermakna, pesan gaya conventional-commit berbahasa Indonesia, contoh:
  - `feat: lengkapi kode belakang A, B, D, E, F`
  - `feat: lengkapi S Mojokerto/Jombang dan koreksi W Sidoarjo`
  - `fix: hapus duplikat Konawe (DT)`
  Bila perubahan mengoreksi pola, sebutkan wilayah yang terdampak di body
  commit (tanpa menulis plat ujinya).
- **Verifikasi sebelum push:** parse CSV (semua baris 4 kolom), cek tidak ada
  duplikat `Kota+Kode Huruf Depan`, cek baris kosong hanya bila memang belum
  ada di sumber (dan ada keterangannya), lalu jalankan plat uji eksternal
  (di luar repo) di atas.
- **Merge WAJIB `--no-ff`.** Setiap merge (feature → `dev`, `dev` → `main`)
  memakai `git merge --no-ff` agar selalu terlihat sebagai merge commit
  di graph. Dilarang merge fast-forward biasa. Bila hasil merge ternyata
  "Already up to date" (branch sumber sudah ancestor target), buat marker
  merge commit dengan parent ganda (tree target tidak berubah) supaya
  niat merge-nya tetap tercatat — jangan mengklaim sudah merge bila
  sebenarnya belum ada merge commit.
- **Push:** `git push origin <feature-branch>`. Tanpa force-push untuk
  perbaikan biasa — cukup commit fix baru. Force-push hanya untuk
  mengganti commit sendiri yang belum terpakai orang lain, dan hanya
  dengan `--force-with-lease`, jangan `--force` polos.
- File bantu sekali pakai (parser, skrip fetch, dump wiki) **jangan**
  di-commit; hapus setelah dipakai. Repo bersih = hanya perubahan data/docs.

## Kontribusi data

- Kolom `Keterangan`: pakai untuk varian kota/kabupaten, kode lama
  (`Berubah menjadi W per Agustus 2021`), gabungan provinsi/pulau, atau
  status belum dialokasikan. Kosongkan bila tidak perlu.
- Urutan baris: pertahankan urutan CSV yang ada; baris baru diletakkan
  berdekatan dengan kode depannya (Sumatra di awal, blok Papua setelah PB).
- Encoding CSV: UTF-8 dengan CRLF (sesuai file lama), header persis:
  `Kota,Kode Huruf Depan,Kode Huruf Belakang,Keterangan`.
