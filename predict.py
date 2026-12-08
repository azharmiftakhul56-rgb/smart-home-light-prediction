
import pickle
import pandas as pd

# Membuka model yang sudah disimpan
with open("light_model.pkl", "rb") as file:
    saved_data = pickle.load(file)

model = saved_data["model"]
encoder_light = saved_data["encoder_light"]
encoder_person = saved_data["encoder_person"]
encoder_status = saved_data["encoder_status"]

print("================================")
print(" SMART HOME LIGHT PREDICTION")
print("================================")

# Memasukkan kondisi ruangan
cahaya = input("Kondisi cahaya (gelap/terang): ").lower().strip()
orang = input("Ada orang? (ya/tidak): ").lower().strip()

# Validasi input
if cahaya not in ["gelap", "terang"]:
    print("Input cahaya tidak valid!")
elif orang not in ["ya", "tidak"]:
    print("Input keberadaan orang tidak valid!")
else:
    # Mengubah input menjadi angka
    data_baru = pd.DataFrame({
        "light_level": [
            encoder_light.transform([cahaya])[0]
        ],
        "person_present": [
            encoder_person.transform([orang])[0]
        ]
    })

    # Melakukan prediksi
    hasil = model.predict(data_baru)

    status = encoder_status.inverse_transform(hasil)

    print("\nHasil prediksi lampu:", status[0].upper())
    print("Prediksi berhasil!")
