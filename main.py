#!/usr/bin/env python3
# Alasan terlambat satu baris: telepon tak terlihat dari balita tetangga.
# Program ini hanya menuliskan kalimat final ke berkas keluaran.

import pathlib

def rakit_alasan_telepon_bayangan():
    # Dua ketukan: serah terima teleponnya, lalu risiko menutupnya.
    serah_terima = "Sorry \u2014 my neighbor's toddler handed me an invisible phone"
    risiko_menutup = "hanging up on Grandma felt legally risky"
    return f"{serah_terima}, and {risiko_menutup}."


kalimat_final = rakit_alasan_telepon_bayangan()

# Jaga gerbang entri: tepat satu baris, panjang 1-200 karakter.
assert "\n" not in kalimat_final
assert 1 <= len(kalimat_final) <= 200

tujuan = pathlib.Path("/output/entry.txt")
tujuan.parent.mkdir(parents=True, exist_ok=True)
tujuan.write_text(kalimat_final + "\n", encoding="utf-8")
