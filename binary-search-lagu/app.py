# Mengimpor Flask untuk membuat aplikasi web
# render_template digunakan untuk menghubungkan python dengan HTML
# Request digunakan untuk mengambil input dari pengguna
from flask import Flask, render_template, request  

app = Flask(__name__)  # Membuat objek aplikasi flask

# Dictionary untuk menyimpan riwayat pencarian berdasarkan album
search_history = {

    "evermore": [],

    "folklore": [],

    "midnights": []
}

# Dictionary untuk menyimpan data album dan data lagu
# Key berupa nama album
# Value berupa list lagu yang terdapat pada album
albums = {"evermore": ["champagne problems", "closure", "coney island", "cowboy like me", "dorothea", "evermore", "gold rush",
    "happiness", "ivy", "long story short", "marjorie", "no body no crime", "right where you left me", "tolerate it", "willow"],

    "folklore": [
    "august", "betty", "cardigan", "epiphany", "exile","hoax", "illicit affairs", "invisible string", "mad woman",
    "mirrorball", "my tears ricochet", "peace", "seven", "the 1", "the lakes", "the last great american dynasty",
    "this is me trying"],

    "midnights": ["anti-hero", "bejeweled", "karma", "labyrinth", "lavender haze", "maroon", "mastermind", "midnight rain",
                  "question", "snow on the beach", "sweet nothing", "vigilante shit"]
}

 # Fungsi Binary Search untuk mencari lagu pada list yang sudah terurut
 # Data = list lagu yang dicari
 # Target = lagu yang dicari pengguna
def binary_search(data, target):  
    low = 0  # Menentukan indeks awal pencarian
    high = len(data) - 1 # Menentukan indeks akhir pencarian

    while low <= high: # perulangan dilakukan selama area pencarian masih tersedia

        mid = (low + high) // 2 # Menentukan posisi tengah data
        
        # Jika data sama dengan target
        # maka lagu ditemukan
        if data[mid] == target:
            return True
        
        # Jika terget berada setelah data tengah
        # maka pencarian dipindahkan ke sisi kanan
        elif data[mid] < target:
            low = mid+1
        
        # jika target berada sebelum data tengah
        # maka pencarian dipindahkan ke sisi kiri
        else:
            high = mid - 1
    
    # Jika proses selesai dan lagu tidak ditemukan
    return False

# Menampilkan seluruh data album dan lagu pada terminal
print("\n==== DATA ALBUM TAYLOR SWIFT ====")

for album, songs in albums.items():
    print(f"\nAlbum: {album}")
    for song in songs:
          print("-", song)

# Route utama aplikasi
# Route '/' akan dijalankan saat pengguna membuka aplikasi
# GET digunakan saat halaman utama terbuka
# POST digunakan saat pengguna melakukan pencarian
@app.route('/', methods=['GET', 'POST'])
def home():
    
    # variabel untuk menyimpan hasil pencarian
    result = ""
    
    # Album default ketika pertama kali aplikasi dibuka
    selected_album = "evermore"

    result = ""
    
    # Mengambil daftar lagu dari album default
    songs = albums[selected_album]
    
    # menghitung jumlah lagu dalam album
    total_songs = len(songs)

    keyword = ""

    if request.method == 'POST':    # Mengecek apakah pengguna menekan tombol search

        selected_album = request.form['album'] # mengambil album yang dipilih pengguna
        
        # mengambil input judul lagu
        # strip() menghapus spasi kosong
        # lower() mengubah huruf menjadi kecil
        keyword = request.form['keyword'].strip().lower() 

        songs = albums[selected_album] # mengambil daftar lagu dari album yang dipilih
        
        total_songs =len(songs) # menghitung ulang jumlah lagu
      
        if keyword == "":  # jika input kosong
            result = ""    # Tidak melakukan pencarian
        
        else:
          # lagu hanya disimpan jika belum pernah dicari
          if keyword not in search_history[selected_album]: 
            search_history[selected_album].append(keyword)
          
          # menjalankan binary search
          if binary_search(songs, keyword):   
            result = f'Lagu "{keyword}" ditemukan di album {selected_album}' # pesan jika lagu ditemukan
          else:
            result = f'Lagu "{keyword}" tidak ditemukan di album {selected_album}' # pesan jika lagu tidak ditemukan

    # mengirim data dari python ke halaman  html
    return render_template(
        'index.html',
        result=result, # Hasil pencarian
        albums=albums.keys(), # Daftar album untuk dropdown
        history=search_history[selected_album], # Riwayat prncarian album yang dipilih
        selected_album=selected_album, # Album yang sedang aktif 
        total_songs=total_songs, # jumlah lagu dalam album
        image=selected_album + ".jpg", # menentukan background sesua album
        keyword=keyword
    )

# menjalankan aplikasi flask
# program dijalankan dalam mode debug
# pembaruan kode akan otomatis diperbarui
if __name__ == '__main__':
    app.run(debug=True) 