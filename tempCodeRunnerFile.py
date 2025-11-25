import sqlite3
import tkinter as tk
from tkinter import messagebox

# ==============================
# 1. KONEKSI DATABASE
# ==============================
conn = sqlite3.connect("nilai_siswa.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS nilai_siswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_siswa TEXT,
    biologi INTEGER,
    fisika INTEGER,
    inggris INTEGER,
    prediksi_fakultas TEXT
)
""")
conn.commit()

# ==============================
# 2. FUNGSI PREDIKSI
# ==============================
def prediksi_fakultas(bio, fis, ing):
    if bio > fis and bio > ing:
        return "Kedokteran"
    elif fis > bio and fis > ing:
        return "Teknik"
    else:
        return "Bahasa"

# ==============================
# 3. FUNGSI SUBMIT (INSERT)
# ==============================
def submit_data():
    nama = entry_nama.get()
    bio = int(entry_bio.get())
    fis = int(entry_fis.get())
    ing = int(entry_ing.get())

    prediksi = prediksi_fakultas(bio, fis, ing)

    cursor.execute("""
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, bio, fis, ing, prediksi))

    conn.commit()
    messagebox.showinfo("Sukses", f"Data berhasil disimpan!\nPrediksi: {prediksi}")
    show_data()

# ==============================
# 4. FUNGSI UPDATE DATA
# ==============================
def update_data():
    try:
        id_value = int(entry_id.get())
    except:
        messagebox.showerror("Error", "Masukkan ID yang benar!")
        return

    nama = entry_nama.get()
    bio = int(entry_bio.get())
    fis = int(entry_fis.get())
    ing = int(entry_ing.get())

    prediksi = prediksi_fakultas(bio, fis, ing)

    cursor.execute("""
        UPDATE nilai_siswa
        SET nama_siswa=?, biologi=?, fisika=?, inggris=?, prediksi_fakultas=?
        WHERE id=?
    """, (nama, bio, fis, ing, prediksi, id_value))

    conn.commit()
    messagebox.showinfo("Update", "Data berhasil diupdate!")
    show_data()

# ==============================
# 5. FUNGSI DELETE DATA
# ==============================
def delete_data():
    try:
        id_value = int(entry_id.get())
    except:
        messagebox.showerror("Error", "Masukkan ID yang benar!")
        return

    cursor.execute("DELETE FROM nilai_siswa WHERE id=?", (id_value,))
    conn.commit()

    messagebox.showinfo("Delete", "Data berhasil dihapus!")
    show_data()

# ==============================
# 6. MENAMPILKAN DATA KE LISTBOX
# ==============================
def show_data():
    listbox.delete(0, tk.END)

    cursor.execute("SELECT * FROM nilai_siswa")
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

# ==============================
# 7. GUI TKINTER
# ==============================
root = tk.Tk()
root.title("Prediksi Fakultas - Update Delete SQLite")

# ID
tk.Label(root, text="ID (Update/Delete)").grid(row=0, column=0, sticky="w")
entry_id = tk.Entry(root)
entry_id.grid(row=0, column=1)

# Nama
tk.Label(root, text="Nama Siswa").grid(row=1, column=0, sticky="w")
entry_nama = tk.Entry(root)
entry_nama.grid(row=1, column=1)

# Biologi
tk.Label(root, text="Nilai Biologi").grid(row=2, column=0, sticky="w")
entry_bio = tk.Entry(root)
entry_bio.grid(row=2, column=1)

# Fisika
tk.Label(root, text="Nilai Fisika").grid(row=3, column=0, sticky="w")
entry_fis = tk.Entry(root)
entry_fis.grid(row=3, column=1)

# Inggris
tk.Label(root, text="Nilai Inggris").grid(row=4, column=0, sticky="w")
entry_ing = tk.Entry(root)
entry_ing.grid(row=4, column=1)

# Tombol Submit
btn_submit = tk.Button(root, text="Submit", command=submit_data, bg="lightgreen")
btn_submit.grid(row=5, column=0, columnspan=2, pady=5)

# Tombol Update
btn_update = tk.Button(root, text="Update Data", command=update_data, bg="lightblue")
btn_update.grid(row=6, column=0, columnspan=2, pady=5)

# Tombol Delete
btn_delete = tk.Button(root, text="Delete Data", command=delete_data, bg="salmon")
btn_delete.grid(row=7, column=0, columnspan=2, pady=5)

# Listbox
listbox = tk.Listbox(root, width=70)
listbox.grid(row=8, column=0, columnspan=2, pady=10)

show_data()

root.mainloop()
