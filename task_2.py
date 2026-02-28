from tkinter import *
from tkinter import ttk
import psutil

root = Tk()
root.title("Системный мониторинг")
root.geometry("600x50")

tree = ttk.Treeview(root, columns=("cpu", "memory", "disk"), show="headings")
tree.heading("cpu", text="Процессор")
tree.heading("memory", text="Память")
tree.heading("disk", text="Диск")
tree.pack(fill="both", expand=True)

while True:
    cpu = psutil.cpu_percent(interval=3)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    for i in tree.get_children():
        tree.delete(i)

    tree.insert("", "end", values=(f"{cpu}%", f"{memory}%", f"{disk}%"))

    root.update()