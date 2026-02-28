from tkinter import *
from tkinter import ttk
import requests

root = Tk()
root.title("Проверка соединений")
root.geometry("700x150")

tree = ttk.Treeview(root, columns=("url", "status", "code"), show="headings")
tree.heading("url", text="URL")
tree.heading("status", text="Статус")
tree.heading("code", text="Код")
tree.pack(fill="both", expand=True)

urls = [
    "https://github.com",
    "https://www.binance.com",
    "https://tomtit.tomsk.ru",
    "https://jsonplaceholder.typicode.com",
    "https://moodle.tomtit-tomsk.ru"
]

for url in urls:
    try:
        result = requests.get(url, timeout=5)
        code = result.status_code

        if code == 200:
            status = "доступен"
        elif code == 403:
            status = "вход запрещен"
        elif code == 404:
            status = "не найден"
        elif code >= 500:
            status = "ошибка сервера"
        else:
            status = "не доступен"

    except requests.exceptions.RequestException:
        status = "Ошибка соединения"
        code = "—"

    tree.insert("", "end", values=(url, status, code))

root.mainloop()