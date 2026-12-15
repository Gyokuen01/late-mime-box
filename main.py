"""Alasan terlambat paling setia pada pertunjukan jalanan.

Program kecil ini dibuat untuk kompetisi one-liner: satu baris
alasan terlambat yang harus tercetak persis ke stdout, tanpa
tambahan spasi, tanpa baris kedua, tanpa improvisasi.
"""

# Baris finalnya. Tanda pisah panjang di tengah memang disengaja,
# begitu juga apostrof pada kata pertama sesudah nama alasan ini.
ALASAN_TERLAMBAT = (
    "Sorry I'm late — a mime trapped me in an invisible box, "
    "and I refused to be the one who ruined the bit."
)


PANJANG_DIHARAPKAN = 103


def cetak_alasan() -> None:
    """Cetak satu-satunya baris yang menjadi isi program ini.

    Panjangnya diperiksa dulu supaya suntingan iseng di masa depan
    ketahuan sebelum baris yang salah sempat tercetak.
    """
    assert len(ALASAN_TERLAMBAT) == PANJANG_DIHARAPKAN
    print(ALASAN_TERLAMBAT)


def main() -> None:
    """Titik masuk program; tidak menerima argumen apa pun."""
    cetak_alasan()


if __name__ == "__main__":
    main()
