from tkinter import *
from tkinter import ttk
import requests

BASE_URL = "https://api.github.com"


def print_to_ui(text):
    output_text.config(state=NORMAL)
    output_text.insert(END, text + "\n")
    output_text.config(state=DISABLED)
    output_text.see(END)


def clear_ui():
    output_text.config(state=NORMAL)
    output_text.delete("1.0", END)
    output_text.config(state=DISABLED)


def find_profile():
    username = input_entry.get()
    if not username: return
    clear_ui()

    user_res = requests.get(f"{BASE_URL}/users/{username}")
    disc_res = requests.get(f"{BASE_URL}/search/issues", params={"q": f"author:{username} type:discussions"})

    if user_res.status_code == 200:
        data = user_res.json()
        d_count = disc_res.json().get("total_count", 0) if disc_res.status_code == 200 else 0

        info = {
            "Имя": data.get("name"),
            "Ссылка": data.get("html_url"),
            "Репозиториев": data.get("public_repos"),
            "Обсуждений": d_count,
            "Подписок": data.get("following"),
            "Подписчиков": data.get("followers")
        }
        for key, val in info.items():
            print_to_ui(f"{key}: {val}")
    else:
        print_to_ui("Пользователь не найден")


def get_repos():
    username = input_entry.get()
    if not username: return
    clear_ui()

    response = requests.get(f"{BASE_URL}/users/{username}/repos")
    if response.status_code == 200:
        repos = response.json()
        for r in repos:
            print_to_ui(f" {r.get('name')}")
            print_to_ui(f"   URL: {r.get('html_url')}")
            print_to_ui(f"   Язык: {r.get('language')} | Видимость: {r.get('visibility')}")
            print_to_ui(f"   Просмотры: {r.get('watchers_count')} | Ветка: {r.get('default_branch')}")
            print_to_ui("-" * 30)
    else:
        print_to_ui("Репозитории не найдены.")


def search_repos():
    query = input_entry.get()
    if not query: return
    clear_ui()

    response = requests.get(f"{BASE_URL}/search/repositories", params={"q": query})
    if response.status_code == 200:
        items = response.json().get("items", [])[:20]
        for res in items:
            print_to_ui(f"→ {res.get('full_name')}")
            print_to_ui(f"   {res.get('html_url')}\n")
    else:
        print_to_ui("Ничего не найдено.")


root = Tk()
root.title("GitHub API Client")
root.geometry("650x500")

style = ttk.Style()
main_frame = ttk.Frame(root, padding="10")
main_frame.pack(fill=BOTH, expand=True)

ttk.Label(main_frame, text="Введите имя пользователя или название репозитория:").pack(pady=5)
input_entry = ttk.Entry(main_frame, width=60)
input_entry.pack(pady=5)

btn_frame = ttk.Frame(main_frame)
btn_frame.pack(pady=10)

ttk.Button(btn_frame, text="Профиль", command=find_profile).pack(side=LEFT, padx=5)
ttk.Button(btn_frame, text="Все репозитории", command=get_repos).pack(side=LEFT, padx=5)
ttk.Button(btn_frame, text="Поиск по названию", command=search_repos).pack(side=LEFT, padx=5)

output_text = Text(main_frame, state=DISABLED, font=("Consolas", 10), bg="#fcfcfc")
output_text.pack(fill=BOTH, expand=True, padx=5, pady=5)

root.mainloop()