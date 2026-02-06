import tkinter as tk
from tkinter import ttk, messagebox

BIAYA_PER_JAM = 2000
data_parkir = []

def hitung_biaya():
    try:
        plat = entry_plat.get()
        masuk = int(entry_masuk.get())
        keluar = int(entry_keluar.get())

        if keluar <= masuk:
            messagebox.showerror("Error", "Waktu keluar harus lebih besar!")
            return

        lama = keluar - masuk
        biaya = lama * BIAYA_PER_JAM

        entry_biaya.delete(0, tk.END)
        entry_biaya.insert(0, f"Rp {biaya}")

        data = (plat, masuk, keluar, biaya)
        data_parkir.append(data)

        tree_keluar.insert("", tk.END, values=data)
        update_terbanyak()

        entry_plat.delete(0, tk.END)
        entry_masuk.delete(0, tk.END)
        entry_keluar.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Input waktu harus angka!")

def update_terbanyak():
    for item in tree_banyak.get_children():
        tree_banyak.delete(item)

    data_sorted = sorted(data_parkir, key=lambda x: x[3], reverse=True)
    for d in data_sorted[:5]:
        tree_banyak.insert("", tk.END, values=d)

# === Window ===
root = tk.Tk()
root.title("Aplikasi Parkir Kelompok 6")
root.geometry("800x450")

# === Input Frame ===
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="No Plat Polisi").grid(row=0, column=0)
entry_plat = tk.Entry(frame_input)
entry_plat.grid(row=0, column=1)

tk.Label(frame_input, text="Waktu Masuk").grid(row=1, column=0)
entry_masuk = tk.Entry(frame_input)
entry_masuk.grid(row=1, column=1)

tk.Label(frame_input, text="Waktu Keluar").grid(row=2, column=0)
entry_keluar = tk.Entry(frame_input)
entry_keluar.grid(row=2, column=1)

tk.Label(frame_input, text="Biaya").grid(row=3, column=0)
entry_biaya = tk.Entry(frame_input)
entry_biaya.grid(row=3, column=1)

tk.Button(frame_input, text="Hitung", command=hitung_biaya).grid(row=4, column=1, pady=5)

# === Info Biaya ===
tk.Label(root, text="Biaya Per Jam", font=("Arial", 12)).pack()
tk.Label(root, text="Rp. 2.000", fg="red", font=("Arial", 18, "bold")).pack()

# === Tabel ===
frame_table = tk.Frame(root)
frame_table.pack(pady=10)

cols = ("No Plat", "Masuk", "Keluar", "Biaya")

tk.Label(frame_table, text="List Pelanggan Urut Terakhir Keluar").grid(row=0, column=0)
tree_keluar = ttk.Treeview(frame_table, columns=cols, show="headings", height=5)
for c in cols:
    tree_keluar.heading(c, text=c)
tree_keluar.grid(row=1, column=0, padx=10)

tk.Label(frame_table, text="List Pelanggan Banyak Bayar").grid(row=0, column=1)
tree_banyak = ttk.Treeview(frame_table, columns=cols, show="headings", height=5)
for c in cols:
    tree_banyak.heading(c, text=c)
tree_banyak.grid(row=1, column=1, padx=10)

root.mainloop()
