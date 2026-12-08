
# Smart Home Light Prediction Using Machine Learning

## 1. Deskripsi Proyek
Proyek ini merupakan implementasi Machine Learning sederhana pada bidang Smart Home untuk memprediksi status lampu secara otomatis berdasarkan kondisi cahaya dan keberadaan orang di dalam ruangan.

Sistem menggunakan algoritma Decision Tree Classifier.

## 2. Tujuan
- Menerapkan Machine Learning pada Smart Home.
- Memprediksi status lampu ON atau OFF.
- Mengolah dan membersihkan dataset.
- Melatih dan menguji model Machine Learning.

## 3. Dataset
Dataset dibuat secara simulasi menggunakan Python dengan 120 baris data.

Atribut dataset:
- light_level: kondisi cahaya (gelap/terang).
- person_present: keberadaan orang (ya/tidak).
- light_status: status lampu (ON/OFF).

## 4. Metode
Algoritma yang digunakan:
Decision Tree Classifier.

Tahapan:
1. Membuat dataset.
2. Melakukan data cleaning.
3. Mengubah data kategori menjadi numerik.
4. Membagi data training dan testing.
5. Melatih model.
6. Menguji hasil prediksi.
7. Menyimpan model dalam format PKL.

## 5. Hasil
Model memperoleh akurasi pengujian sebesar 100% pada dataset simulasi yang digunakan.

Catatan: hasil tersebut berlaku untuk dataset simulasi ini dan tidak menjamin performa yang sama pada kondisi rumah nyata.

## 6. Teknologi
- Python
- Pandas
- Scikit-learn
- Pickle
- Google Colab
- GitHub

## 7. Struktur Repository
```text
smart-home-light-prediction/
├── smart_home.csv
├── smart_home_clean.csv
├── light_model.pkl
├── predict.py
├── requirements.txt
└── README.md
```

## 8. Cara Menjalankan Program

Pastikan Python sudah terpasang.

Install library:
```bash
pip install -r requirements.txt
```

Jalankan program:
```bash
python predict.py
```

Masukkan kondisi cahaya:
- gelap
- terang

Masukkan keberadaan orang:
- ya
- tidak

Program akan menampilkan prediksi status lampu ON atau OFF.

## 9. Kesimpulan
Proyek ini berhasil menerapkan algoritma Decision Tree Classifier untuk memprediksi status lampu pada simulasi Smart Home. Model dapat menerima input kondisi ruangan dan menghasilkan prediksi secara otomatis.

## 10. Anggota Kelompok
1. [Ahmed Khana Al Majid]
2. [Bilqis Miftakhul Azhar]
3. [Cika Herdanis Septiana]

## 11. Repository
https://github.com/azharmiftakhul56-rgb/smart-home-light-prediction

