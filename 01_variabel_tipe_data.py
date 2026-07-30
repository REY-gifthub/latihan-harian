# Latihan: Variabel & Tipe Data di Python

# --- 1. Membuat Variabel ---
judul_lagu = "Blinding Lights"
durasi_detik = 200
tempo_bpm = 171.0
lagu_populer = True

print(judul_lagu)
print(durasi_detik)
print(tempo_bpm)
print(lagu_populer)

# --- 2. Cek tipe data pakai type() ---
print(type(judul_lagu))      #<class 'str'>   -> teks
print(type(durasi_detik))    #<class 'int'>   -> bilangan bulat
print(type(tempo_bpm))       #<class 'float'> -> bilangan desimal
print(type(lagu_populer))    #<class 'bool'>  -> True/False

# --- 3. Operasi dasar sesuai tipe data ---

# String: bisa digabung (concatenate) pakai +
artis = "The Weekend"
info_lagu = judul_lagu + "oleh" + artis
print(info_lagu)

# Lebih rapi pakai f-string
info_laguv2 = f"{judul_lagu} oleh {artis}, dengan durasi {durasi_detik} detik"
print(info_laguv2)

# Angka: bisa dihitung matematika
durasi_menit = durasi_detik / 60
print(f"durasi dalam menit: {durasi_menit:.2f}")  #.2f = bulatkan 2 angka desimal

# Boolean: dipakai buat kondisi logika
if lagu_populer:
    print("Lagu ini termasuk populer!")

# --- 4. Type casting (mengubah 1 tipe ke tipe lain) ---
durasi_string = "200"              # ini string, bukan angka
durasi_angka = int(durasi_string)  # ubah jadi int biar bisa dihitung
print(durasi_angka + 10)           # sekarang bisa dijumlah

tempo_int = int(tempo_bpm)         # float ke int (buang angka desimal, bukan dibulatkan)
print(tempo_int)                   # hasil: 171

# --- 5. Latihan: coba tebak dulu hasilnya sebelum run ---
energy = "0.8"
print(type(energy))          # ini str, walau isinya angka
energy_angka = float(energy)
print(type(energy_angka))    # sekarang jadi float
print(energy_angka * 100)    # ubah ke persen

