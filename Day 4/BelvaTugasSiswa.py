import tkinter as tk
from tkinter import messagebox

def simpan_data():
    data = {
        "Nama": entry_nama.get(),
        "Tanggal Lahir": entry_ttl.get(),
        "Asal Sekolah": entry_asal.get(),
        "NISN": entry_nisn.get(),
        "Nama Ayah": entry_ayah.get(),
        "Nama Ibu": entry_ibu.get(),
        "No HP": entry_hp.get(),
        "Alamat": text_alamat.get("1.0", tk.END)
    }
    messagebox.showinfo("Simpan", "Data berhasil disimpan!")

def hapus_data():
    entry_nama.delete(0, tk.END)
    entry_ttl.delete(0, tk.END)
    entry_asal.delete(0, tk.END)
    entry_nisn.delete(0, tk.END)
    entry_ayah.delete(0, tk.END)
    entry_ibu.delete(0, tk.END)
    entry_hp.delete(0, tk.END)
    text_alamat.delete("1.0", tk.END)

# Window
root = tk.Tk()
root.title("Data Siswa Baru")
root.geometry("600x650")
root.configure(bg="#e6e6e6")

# Header
header = tk.Frame(root, bg="#9be7ea", height=60)
header.pack(fill="x")
tk.Label(header, text="DATA SISWA BARU", bg="#9be7ea",
         font=("Arial", 18, "bold")).pack(pady=15)

# Form Frame
form = tk.Frame(root, bg="#e6e6e6")
form.pack(padx=20, pady=10, fill="both", expand=True)

def label_entry(text, row):
    tk.Label(form, text=text, bg="#e6e6e6").grid(row=row, column=0, sticky="w", pady=5)
    entry = tk.Entry(form, width=50)
    entry.grid(row=row+1, column=0, pady=2)
    return entry

entry_nama = label_entry("Nama Lengkap", 0)
entry_ttl = label_entry("Tanggal Lahir", 2)
entry_asal = label_entry("Asal Sekolah", 4)
entry_nisn = label_entry("NISN", 6)
entry_ayah = label_entry("Nama Ayah", 8)
entry_ibu = label_entry("Nama Ibu", 10)
entry_hp = label_entry("Nomor Telepon / HP", 12)

# Alamat
tk.Label(form, text="Alamat", bg="#e6e6e6").grid(row=14, column=0, sticky="w", pady=5)
text_alamat = tk.Text(form, width=50, height=5)
text_alamat.grid(row=15, column=0)

# Footer / Tombol
footer = tk.Frame(root, bg="#7ecad0", height=60)
footer.pack(fill="x", side="bottom")

tk.Button(footer, text="Hapus", bg="#c96a4a", fg="white",
          width=10, command=hapus_data).pack(side="right", padx=10, pady=15)

tk.Button(footer, text="Simpan", bg="#c96a4a", fg="white",
          width=10, command=simpan_data).pack(side="right", pady=15)

root.mainloop()
