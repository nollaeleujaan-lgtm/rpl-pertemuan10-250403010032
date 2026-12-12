
"""Unit test untuk modul penyewaan kostum tari tradisional."""

from unittest.mock import patch
import pytest
import requests

from src.sewa_kostum import (
    hitung_denda_keterlambatan,
    cek_ketersediaan_gudang,
)


# ==========================================================
# 1. PENGUJIAN FUNGSI HITUNG DENDA KETERLAMBATAN
# ==========================================================

@pytest.mark.parametrize("hari, tarif, ekspektasi", [
    (0, 50000, 0),
    (1, 50000, 50000),
    (2, 50000, 100000),
    (3, 50000, 150000),
    (4, 50000, 225000),
    (5, 50000, 275000),
])
def test_hitung_denda_normal(hari, tarif, ekspektasi):
    assert hitung_denda_keterlambatan(
        hari, tarif
    ) == ekspektasi


@pytest.mark.parametrize("hari, tarif, jenis_error", [
    (True, 50000, TypeError),
    ("2", 50000, TypeError),
    (2.5, 50000, TypeError),
    (2, True, TypeError),
    (2, "50000", TypeError),
    (2, 50000.5, TypeError),
])
def test_hitung_denda_tipe_data_salah(hari, tarif, jenis_error):
    with pytest.raises(jenis_error):
        hitung_denda_keterlambatan(hari, tarif)


@pytest.mark.parametrize("hari, tarif", [
    (-1, 50000),
    (2, -50000),
    (-5, -10000),
])
def test_hitung_denda_nilai_negatif(hari, tarif):
    with pytest.raises(ValueError):
        hitung_denda_keterlambatan(hari, tarif)


@pytest.mark.parametrize("hari", [
    366,
    500,
    1000,
])
def test_hitung_denda_melebihi_batas(hari):
    with pytest.raises(ValueError):
        hitung_denda_keterlambatan(hari, 50000)


# ==========================================================
# 2. PENGUJIAN KETERSEDIAAN GUDANG
# ==========================================================

@patch("src.sewa_kostum.requests.get")
def test_cek_gudang_kostum_tersedia(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "tersedia": True
    }

    hasil = cek_ketersediaan_gudang("KST-001")

    assert hasil is True
    mock_get.assert_called_once_with(
        "https://api.inventaris-malang.id/stok/KST-001",
        timeout=3,
    )


@patch("src.sewa_kostum.requests.get")
def test_cek_gudang_kostum_tidak_tersedia(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "tersedia": False
    }

    hasil = cek_ketersediaan_gudang("KST-002")

    assert hasil is False


@patch("src.sewa_kostum.requests.get")
def test_cek_gudang_status_bukan_200(mock_get):
    mock_get.return_value.status_code = 404

    hasil = cek_ketersediaan_gudang("KST-003")

    assert hasil is False


@patch("src.sewa_kostum.requests.get")
def test_cek_gudang_gangguan_jaringan(mock_get):
    mock_get.side_effect = requests.ConnectionError(
        "Koneksi terputus"
    )

    hasil = cek_ketersediaan_gudang("KST-004")

    assert hasil is False


# ==========================================================
# 3. PENGUJIAN EXPLOITATION SAFETY
# ==========================================================

@pytest.mark.parametrize("kode", [
    123,
    None,
    True,
    ["KST-001"],
])
def test_kode_kostum_tipe_salah(kode):
    with pytest.raises(TypeError):
        cek_ketersediaan_gudang(kode)


@pytest.mark.parametrize("kode", [
    "",
    "  ",
    "AB",
    "A" * 21,
])
def test_kode_kostum_panjang_tidak_valid(kode):
    with pytest.raises(ValueError):
        cek_ketersediaan_gudang(kode)


@pytest.mark.parametrize("kode", [
    "../../admin",
    "KST/001",
    "KST_001",
    "KST 001",
])
def test_kode_kostum_karakter_berbahaya(kode):
    with pytest.raises(ValueError):
        cek_ketersediaan_gudang(kode)
