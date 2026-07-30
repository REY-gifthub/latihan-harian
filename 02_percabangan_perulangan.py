# Latihan: Percabangan (if/elif/else) dan Perulangan (for/while)

# --- Contoh 1: Kombinasi for + if/elif/else ---
tempos = [95, 130, 60, 145, 100]

for t in tempos:
    if t > 120:
        print(f"{t} BPM: cepat")
    elif t > 90:
        print(f"{t} BPM: sedang")
    else:
        print(f"{t} BPM: lambat")

# --- Contoh 2: while loop ---
tempo = 60
while tempo < 120:
    print(f"Tempo sekarang: {tempo}")
    tempo += 10

# --- Latihan tambahan: hitung berapa lagu yang "cepat" ---
count_cepat = 0
for t in tempos:
    if t > 120:
        count_cepat += 1
print(f"Jumlah lagu cepat: {count_cepat}")