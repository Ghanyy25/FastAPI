from db import SessionLocal, ItemDB

# Buka koneksi ke database
db = SessionLocal()

# Buat data contoh
item1 = ItemDB(name="Laptop ASUS", description="Vivobook K3605VC keren")
item2 = ItemDB(name="Mouse Wireless", description="Mouse gaming responsif")
item3 = ItemDB(name="Keyboard Mechanic", description="RGB backlit keyboard")

# Masukkan ke database
db.add(item1)
db.add(item2)
db.add(item3)

# Simpan perubahan
db.commit()
db.close()

print("Data dummy berhasil dimasukkan!")