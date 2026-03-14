import tkinter as tk
from tkinter import messagebox

# Data login
user_data = {"Lief": "smktelkomjakarta"}
saldo = 1000000
biodata = {} #dictionary untuk menyimpan info pengguna
entry_biodata = {} #menyimpan input-entry dari pengguna

# === FUNGSI ===
def simpan_biodata():
    
    for key, entry in entry_biodata.items():
        biodata[key] = entry.get()

    if all(biodata.values()):
        biodata_frame.pack_forget()
        login_frame.pack(pady=20)
    else:
        messagebox.showwarning("Input Kurang", "Semua kolom harus diisi!")

def login():
    username = entry_user.get()
    password = entry_pass.get()
    if username in user_data and user_data[username] == password:
        login_frame.pack_forget()
        show_main_menu()
    else:
        messagebox.showerror("Login Gagal", "Username atau Password salah, Coba lagi!")

def show_main_menu():
    menu_frame.pack(pady=10)

def cek_saldo():
    label_info.config(text=f"Saldo Anda: Rp {saldo:,}")

def setor_tunai():
    global saldo
    try:
        jumlah = int(entry_setor.get())
        if jumlah > 0:
            saldo += jumlah
            label_info.config(text=f"Setoran Rp {jumlah:,} berhasil.")
            entry_setor.delete(0, tk.END)
        else:
            raise ValueError
    except:
        messagebox.showwarning("Input salah", "Masukkan jumlah yang valid")

def tarik_tunai():
    global saldo
    try:
        jumlah = int(entry_tarik.get())
        if 0 < jumlah <= saldo:
            saldo -= jumlah
            label_info.config(text=f"Penarikan Rp {jumlah:,} berhasil.")
            entry_tarik.delete(0, tk.END)
        else:
            messagebox.showwarning("Gagal", "Saldo tidak cukup atau input tidak valid")
    except:
        messagebox.showwarning("Input salah", "Masukkan jumlah yang valid")

def transfer():
    global saldo
    try:
        jumlah = int(entry_transfer.get())
        tujuan = entry_rekening.get()
        if not tujuan:
            messagebox.showwarning("Rekening Kosong", "Masukkan rekening tujuan")
            return
        if 0 < jumlah <= saldo:
            saldo -= jumlah
            label_info.config(text=f"Transfer Rp {jumlah:,} ke {tujuan} berhasil.")
            entry_transfer.delete(0, tk.END)
            entry_rekening.delete(0, tk.END)
        else:
            messagebox.showwarning("Gagal", "Saldo tidak cukup atau input tidak valid")
    except:
        messagebox.showwarning("Input salah", "Masukkan jumlah yang valid")

def keluar():
    messagebox.showinfo("Terima Kasih", f"Terima kasih telah menggunakan ATM, {biodata.get('nama', 'User')}!")
    root.destroy()

# === GUI ===
root = tk.Tk()
root.title("Sistem ATM - GUI")
root.geometry("430x550")
root.resizable(False, False)

# === BIODATA FRAME ===
biodata_frame = tk.Frame(root)
tk.Label(biodata_frame, text="PROJECT 2 PEMOGRAMAN DASAR SEMESTER 2 TAHUN AJARAN 2024 - 2025", wraplength=380, justify="center", font=("Arial", 10, "bold")).pack(pady=10)
tk.Label(biodata_frame, text="SELAMAT DATANG DI PROGRAM ATM BERBASIS GUI TKINTER", wraplength=380, justify="center").pack()
tk.Label(biodata_frame, text="KELAS X TEL 8", font=("Arial", 10)).pack(pady=5)
tk.Label(biodata_frame, text="Isi Biodata", font=("Arial", 14, "bold")).pack(pady=10)
 
for label_text, key in [
    ("Nama Lengkap", "nama"),
    ("Nomor Absen", "absen"),
    ("Kelas", "kelas"),
    ("Hari dan Tanggal", "hari_tanggal"),
    ("Guru Mata Pelajaran", "guru")
]:
    tk.Label(biodata_frame, text=label_text).pack()
    entry = tk.Entry(biodata_frame)
    entry.pack(pady=2)
    entry_biodata[key] = entry

tk.Button(biodata_frame, text="Lanjut ke Login", command=simpan_biodata).pack(pady=10)
biodata_frame.pack(pady=30)

# === LOGIN FRAME ===
login_frame = tk.Frame(root)
tk.Label(login_frame, text="Login ATM", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(login_frame, text="Username").pack()
entry_user = tk.Entry(login_frame)
entry_user.pack()
tk.Label(login_frame, text="Password").pack()
entry_pass = tk.Entry(login_frame, show="*")
entry_pass.pack()
tk.Button(login_frame, text="Login", command=login).pack(pady=10)

# === MENU ATM FRAME ===
menu_frame = tk.Frame(root)
tk.Label(menu_frame, text="Menu ATM", font=("Arial", 16, "bold")).pack(pady=10)
tk.Button(menu_frame, text="Cek Saldo", width=30, command=cek_saldo).pack(pady=5)

# Setor Tunai
frame_setor = tk.Frame(menu_frame)
tk.Label(frame_setor, text="Setor Tunai").grid(row=0, column=0, sticky="w")
entry_setor = tk.Entry(frame_setor, width=20)
entry_setor.grid(row=1, column=0, padx=5)
tk.Button(frame_setor, text="Setor", width=15, command=setor_tunai).grid(row=1, column=1, padx=5)
frame_setor.pack(pady=5)

# Tarik Tunai
frame_tarik = tk.Frame(menu_frame)
tk.Label(frame_tarik, text="Tarik Tunai").grid(row=0, column=0, sticky="w")
entry_tarik = tk.Entry(frame_tarik, width=20)
entry_tarik.grid(row=1, column=0, padx=5)
tk.Button(frame_tarik, text="Tarik", width=15, command=tarik_tunai).grid(row=1, column=1, padx=5)
frame_tarik.pack(pady=5)

# Transfer
frame_transfer = tk.Frame(menu_frame)
tk.Label(frame_transfer, text="Transfer Uang").grid(row=0, column=0, columnspan=2, sticky="w")
entry_rekening = tk.Entry(frame_transfer, width=35)
entry_rekening.insert(0, "Nomor Rekening Tujuan")
entry_rekening.grid(row=1, column=0, columnspan=2, pady=2)
entry_transfer = tk.Entry(frame_transfer, width=20)
entry_transfer.grid(row=2, column=0, padx=5)
tk.Button(frame_transfer, text="Transfer", width=15, command=transfer).grid(row=2, column=1, padx=5)
frame_transfer.pack(pady=5)

tk.Button(menu_frame, text="Keluar", width=30, command=keluar).pack(pady=15)
label_info = tk.Label(menu_frame, text="", fg="green", font=("Arial", 10))
label_info.pack()

root.mainloop()
