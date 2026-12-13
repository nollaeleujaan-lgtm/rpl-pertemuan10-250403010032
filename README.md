# Program Penyewaan Kostum Tari Tradisional

## 1. Deskripsi Program

Program ini merupakan aplikasi sederhana untuk membantu proses penyewaan kostum tari tradisional. Program memiliki fungsi untuk menghitung denda keterlambatan pengembalian kostum dan memeriksa ketersediaan stok kostum di gudang.

## 2. Struktur Folder

```text
rpl-pertemuan10-250403010032/
├── Dokumentasi/
├── src/
│   ├── __init__.py
│   └── sewa_kostum.py
├── tests/
│   ├── __init__.py
│   └── test_sewa_kostum.py
├── .gitignore
└── README.md
```

## 3. Instalasi

Pastikan Python sudah terpasang. Aktifkan virtual environment, kemudian instal library yang dibutuhkan:

```bash
pip install pytest pytest-cov flake8 requests
```

## 4. Perintah Menjalankan Pengujian

**a. Menjalankan seluruh unit test**

```bash
pytest -v
```

**b. Menjalankan pengujian dengan code coverage**

```bash
pytest --cov=src --cov-branch --cov-report=term-missing
```

**c. Memeriksa kualitas kode menggunakan Flake8**

```bash
flake8 src/ tests/ --max-line-length=88
```

## 5. Hasil Pengujian

Berdasarkan pengujian yang telah dilakukan:

- Unit testing: 34 pengujian berhasil.
- Code coverage: 100%.
- Flake8: Tidak ditemukan kesalahan format atau penulisan kode.

## 6. Kesimpulan

Program penyewaan kostum tari tradisional telah melalui pengujian unit, pemeriksaan code coverage, dan pemeriksaan kualitas kode. Seluruh 34 pengujian berhasil dijalankan dengan tingkat coverage sebesar 100%.
