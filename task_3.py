from tkinter import *
from tkinter import ttk
import requests
import json

DATA_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
SAVE_FILE = "resource/save.json"

try:
    with open(SAVE_FILE, 'r', encoding='utf-8') as file:
        groups = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    groups = {}

rates = {}
try:
    response = requests.get(DATA_URL, timeout=5)
    rates = response.json().get('Valute', {})
except requests.exceptions.RequestException:
    pass

def save_data():
    with open(SAVE_FILE, 'w', encoding='utf-8') as room:
        json.dump(groups, room, ensure_ascii=False, indent=4)

def view_groups():
    tree.delete(*tree.get_children())
    for name, v_list in groups.items():
        tree.insert("", "end", values=(name, "Группа", ", ".join(v_list)))
    btn_back.pack_forget()
    edit_panel.pack(fill="x", side="bottom", pady=10)

def show_all():
    tree.delete(*tree.get_children())
    for code, data in rates.items():
        tree.insert("", "end", values=(code, data['Name'], f"{data['Value']} руб."))
    edit_panel.pack_forget()
    btn_back.pack(fill="x", side="bottom", pady=5)

def find_val():
    code_to_find = entry_val.get().upper()
    if code_to_find in rates:
        tree.delete(*tree.get_children())
        d = rates[code_to_find]
        tree.insert("", "end", values=(code_to_find, d['Name'], f"{d['Value']} руб."))
        edit_panel.pack_forget()
        btn_back.pack(fill="x", side="bottom", pady=5)

def new_group():
    name = entry_val.get()
    if name and name not in groups:
        groups[name] = []
        save_data()
        view_groups()
        entry_val.delete(0, END)

def edit_group():
    selected = tree.selection()
    if not selected: return
    g_name = tree.item(selected[0])['values'][0]
    v_code = entry_val.get().upper()
    if g_name in groups and v_code in rates:
        if v_code not in groups[g_name]:
            groups[g_name].append(v_code)
        else:
            groups[g_name].remove(v_code)
        save_data()
        view_groups()
        entry_val.delete(0, END)

def delete_group():
    selected = tree.selection()
    if selected:
        g_name = tree.item(selected[0])['values'][0]
        if g_name in groups:
            del groups[g_name]
            save_data()
            view_groups()

root = Tk()
root.title("Валютный список")
root.geometry("1200x500")

controls = Frame(root)
controls.pack(fill="x", pady=5)

entry_val = Entry(controls)
entry_val.pack(side="left", padx=5, fill="x", expand=True)

Button(controls, text="Все курсы", command=show_all).pack(side="left")
Button(controls, text="Поиск валюты", command=find_val).pack(side="left")
Button(controls, text="Новая группа", command=new_group).pack(side="left")
Button(controls, text="Просмотр групп", command=view_groups).pack(side="left")
Button(controls, text="Сохранить всё", command=save_data).pack(side="left")

tree = ttk.Treeview(root, columns=("id", "name", "well"), show="headings")
tree.heading("id", text="Код / Группа")
tree.heading("name", text="Название")
tree.heading("well", text="Курс / Состав")
tree.pack(fill="both", expand=True)

btn_back = Button(root, text="Вернуться к меню", command=view_groups)
edit_panel = Frame(root)

Label(edit_panel, text="Выделите группу:").pack(side="left", padx=5)
Button(edit_panel, text="Добавить/Удалить валюту", command=edit_group).pack(side="left", padx=2)
Button(edit_panel, text="Удалить группу", command=delete_group).pack(side="left", padx=2)

view_groups()
root.mainloop()