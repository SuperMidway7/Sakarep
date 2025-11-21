import time
import logging
import random
import os

# Setup logging
logging.basicConfig(filename='petualangan_log.txt', level=logging.INFO, format='%(asctime)s - %(message)s')

# Kelas untuk Pemain (rapi dan sistematis)
class Pemain:
    def __init__(self, nama):
        self.nama = nama
        self.nyawa = 100
        self.item = []
        self.skor = 0
        self.waktu_mulai = time.time()
    
    def tambah_item(self, item):
        self.item.append(item)
        self.skor += 10
        log_aktivitas(f"✨ Item '{item}' didapat. Skor: {self.skor}")
    
    def kurangi_nyawa(self, damage):
        self.nyawa -= damage
        if self.nyawa <= 0:
            self.nyawa = 0
            log_aktivitas("💀 Nyawa habis! Game over.")
        else:
            log_aktivitas(f"❤️ Nyawa berkurang {damage}. Nyawa tersisa: {self.nyawa}")
    
    def cek_status(self):
        return f"Nama: {self.nama} | Nyawa: {self.nyawa} | Item: {', '.join(self.item) if self.item else 'Tidak ada'} | Skor: {self.skor}"

# Fungsi log aktivitas (ke file dan console)
def log_aktivitas(pesan):
    logging.info(pesan)
    print(f"LOG: {pesan}")

# Fungsi untuk mendapatkan skenario cerita (diperluas untuk lebih lama)
def dapatkan_skenario():
    return [
        {"deskripsi": "🌲 Kamu di hutan gelap. Apa yang kamu lakukan? 1. Maju ke depan 2. Cari item 3. Istirahat", 
         "pilihan": {1: ("Maju", "⚠ Kamu bertemu monster! Nyawa -20", -20, None), 
                     2: ("Cari", "🔍 Kamu temukan pedang ajaib!", 0, "Pedang Ajaib"), 
                     3: ("Istirahat", "😴 Nyawa +10", 10, None)}},
        
        {"deskripsi": "🌊 Kamu di sungai. Apa yang kamu lakukan? 1. Berenang 2. Cari jembatan 3. Tunggu", 
         "pilihan": {1: ("Berenang", "🌪 Arus kuat! Nyawa -15", -15, None), 
                     2: ("Jembatan", "🛡 Kamu temukan perisai!", 0, "Perisai Kuat"), 
                     3: ("Tunggu", "👹 Monster datang! Nyawa -10", -10, None)}},
        
        {"deskripsi": "💎 Kamu di gua harta. Apa yang kamu lakukan? 1. Ambil harta 2. Periksa jebakan 3. Keluar", 
         "pilihan": {1: ("Ambil", "💥 Harta didapat! Tapi jebakan! Nyawa -30", -30, "Harta Karun"), 
                     2: ("Periksa", "✨ Jebakan dihindari, harta aman!", 0, "Harta Karun"), 
                     3: ("Keluar", "➡ Kamu selamat, tapi tanpa harta.", 0, None)}},
        
        {"deskripsi": "🏘 Kamu menemukan desa terpencil. Apa yang kamu lakukan? 1. Masuk desa 2. Lewat saja 3. Cari makanan", 
         "pilihan": {1: ("Masuk", "🤝 Penduduk ramah, nyawa +15!", 15, None), 
                     2: ("Lewat", "🚶 Tidak ada apa-apa.", 0, None), 
                     3: ("Cari", "🍎 Kamu temukan buah ajaib!", 0, "Buah Ajaib")}},
        
        {"deskripsi": "⛰ Kamu di gunung tinggi. Apa yang kamu lakukan? 1. Naik puncak 2. Cari gua 3. Turun", 
         "pilihan": {1: ("Naik", "💨 Angin kencang! Nyawa -25", -25, None), 
                     2: ("Gua", "💍 Kamu temukan cincin sihir!", 0, "Cincin Sihir"), 
                     3: ("Turun", "👌 Kamu selamat.", 0, None)}},
        
        {"deskripsi": "🌾 Kamu di padang rumput. Apa yang kamu lakukan? 1. Lari cepat 2. Cari bunga 3. Istirahat", 
         "pilihan": {1: ("Lari", "😫 Kamu kelelahan! Nyawa -10", -10, None), 
                     2: ("Bunga", "🌼 Bunga penyembuh! Nyawa +20", 20, None), 
                     3: ("Istirahat", "🧘‍♂️ Nyawa +5", 5, None)}},
        
        {"deskripsi": "🏰 Kamu menemukan kastil tua. Apa yang kamu lakukan? 1. Masuk 2. Cari pintu belakang 3. Hindari", 
         "pilihan": {1: ("Masuk", "⚔ Penjaga kastil! Nyawa -35", -35, None), 
                     2: ("Pintu", "🔑 Kamu temukan kunci emas!", 0, "Kunci Emas"), 
                     3: ("Hindari", "👍 Kamu aman.", 0, None)}},
        
        {"deskripsi": "🌧 Kamu di hutan hujan. Apa yang kamu lakukan? 1. Cari tempat kering 2. Terus jalan 3. Minum air hujan", 
         "pilihan": {1: ("Kering", "🏕 Tempat aman, nyawa +10", 10, None), 
                     2: ("Jalan", "❌ Tersesat! Nyawa -15", -15, None), 
                     3: ("Minum", "💧 Air bersih, nyawa +5", 5, None)}},
        
        {"deskripsi": "🕳 Kamu menemukan sungai bawah tanah. Apa yang kamu lakukan? 1. Telusuri 2. Cari jalan keluar 3. Tunggu", 
         "pilihan": {1: ("Telusuri", "🔮 Kamu temukan kristal!", 0, "Kristal Ajaib"), 
                     2: ("Keluar", "➡ Jalan aman.", 0, None), 
                     3: ("Tunggu", "👾 Monster muncul! Nyawa -20", -20, None)}},
        
        {"deskripsi": "🏔 Kamu di puncak gunung. Apa yang kamu lakukan? 1. Lihat pemandangan 2. Cari harta 3. Turun", 
         "pilihan": {1: ("Lihat", "✨ Inspirasi! Skor +20", 0, None, 20), 
                     2: ("Cari", "💥 Harta tersembunyi! Nyawa -10 tapi dapat item", -10, "Harta Tersembunyi"), 
                     3: ("Turun", "🏁 Kamu selesai petualangan.", 0, None)}},
        
        {"deskripsi": "🌫 Kamu di lembah misterius. Apa yang kamu lakukan? 1. Jelajahi 2. Cari jejak 3. Istirahat", 
         "pilihan": {1: ("Jelajahi", "🔎 Temukan rahasia! Nyawa +25", 25, None), 
                     2: ("Jejak", "🗺 Kamu temukan peta!", 0, "Peta Misterius"), 
                     3: ("Istirahat", "💤 Nyawa +10", 10, None)}},
        
        {"deskripsi": "🌙 Kamu di hutan malam. Apa yang kamu lakukan? 1. Nyalakan api 2. Sembunyi 3. Terus jalan", 
         "pilihan": {1: ("Api", "🔥 Api menarik monster! Nyawa -30", -30, None), 
                     2: ("Sembunyi", "🙈 Aman, nyawa +5", 5, None), 
                     3: ("Jalan", "🕯 Kamu temukan obor!", 0, "Obor Ajaib")}},
        
        {"deskripsi": "🏛 Kamu menemukan kuil kuno. Apa yang kamu lakukan? 1. Masuk 2. Baca prasasti 3. Keluar", 
         "pilihan": {1: ("Masuk", "⚡ Jebakan! Nyawa -40", -40, None), 
                     2: ("Baca", "📜 Kamu belajar sihir! Skor +30", 0, None, 30), 
                     3: ("Keluar", "👌 Aman.", 0, None)}},
        
        {"deskripsi": "🏖 Kamu di pantai. Apa yang kamu lakukan? 1. Berenang 2. Cari kerang 3. Istirahat", 
         "pilihan": {1: ("Berenang", "🌊 Gelombang besar! Nyawa -20", -20, None), 
                     2: ("Kerang", "🐚 Kerang ajaib!", 0, "Kerang Ajaib"), 
                     3: ("Istirahat", "😌 Nyawa +15", 15, None)}},
        
        {"deskripsi": "🌟 Kamu di akhir perjalanan. Apa yang kamu lakukan? 1. Kumpul semua 2. Rayakan 3. Refleksi", 
         "pilihan": {1: ("Kumpul", "📦 Semua item dikumpul!", 0, None), 
                     2: ("Rayakan", "🎉 Skor +50", 0, None, 50), 
                     3: ("Refleksi", "🧘 Nyawa +20", 20, None)}}
    ]

# Fungsi cerita utama (loop pilihan, diperpanjang)
def mulai_petualangan(pemain):
    log_aktivitas(f"🚀 Petualangan dimulai untuk {pemain.nama}.")
    print(f"\nSelamat datang, {pemain.nama}, di Dunia Fantasi! ✨")
    print("Tugasmu: Jelajahi dunia, kumpul item, hindari bahaya, dan temukan harta karun. 🗺️")
    print("Pilih opsi dengan angka. Waktu terbatas per keputusan (20 detik)! ⏳\n")
    
    skenario = dapatkan_skenario()
    waktu_batas = 20
    
    for i, s in enumerate(skenario, 1):
        if pemain.nyawa <= 0:
            break
        
        print(f"\n--- Tahap {i} --- 🔥")
        print(s["deskripsi"])
        
        waktu_mulai = time.time()
        
        try:
            pilihan = int(input("Pilihan Anda (1-3): "))
            waktu_pilih = time.time() - waktu_mulai
            
            if waktu_pilih > waktu_batas:
                log_aktivitas("⏰ Waktu habis! Keputusan acak.")
                pilihan = random.choice(list(s["pilihan"].keys()))
            
            if pilihan in s["pilihan"]:
                data = s["pilihan"][pilihan]
                aksi, hasil, damage, item = data[0], data[1], data[2], data[3]
                skor_ekstra = data[4] if len(data) > 4 else 0
                
                print(f"Kamu memilih: {aksi}. {hasil}")
                
                if damage < 0:
                    pemain.kurangi_nyawa(abs(damage))
                elif damage > 0:
                    pemain.nyawa += damage
                    log_aktivitas(f"💖 Nyawa bertambah {damage}. Nyawa: {pemain.nyawa}")
                
                if item:
                    pemain.tambah_item(item)
                
                if skor_ekstra:
                    pemain.skor += skor_ekstra
                    log_aktivitas(f"🏅 Skor ekstra +{skor_ekstra}. Skor: {pemain.skor}")
            else:
                print("Pilihan tidak valid! ❌")
        
        except ValueError:
            log_aktivitas("⚠ Input tidak valid.")
            print("Input harus angka! 🔢")
        
        except KeyboardInterrupt:
            log_aktivitas("🛑 Petualangan dihentikan.")
            break
    
    # Akhir petualangan
    waktu_total = time.time() - pemain.waktu_mulai
    log_aktivitas("🏁 Petualangan selesai.")
    
    print("\n--- AKHIR PETUALANGAN --- 🏆")
    print(pemain.cek_status())
    print(f"Waktu Total: {waktu_total:.1f} detik ⏳")
    
    if pemain.nyawa > 0 and "Harta Karun" in pemain.item:
        print("🎉 SELAMAT! Kamu menang dengan harta karun!")
        pemain.skor += 50
    else:
        print("😢 Kamu kalah. Coba lagi!")
    
    print(f"Skor Akhir: {pemain.skor} 🏅")
    print("Riwayat lengkap di 'petualangan_log.txt' 📄")

# Fungsi reset log
def reset_log():
    if os.path.exists('petualangan_log.txt'):
        os.remove('petualangan_log.txt')
    log_aktivitas("♻ Log direset.")

if __name__ == "__main__":
    print("=== SIAP UNTUK PERTUALANGAN? === ⚔️")
    print("Tekan Ctrl+C untuk henti. 🛑\n")
    print('Waktu keputusan pemilihan hanya 20 DETIK per tahap! ⏳')
    
    nama_pemain = input("Masukkan nama pemain: ").strip() or "Petualang"
    pemain = Pemain(nama_pemain)
    mulai_petualangan(pemain)
    print("Terima kasih telah bermain! 🙌")
