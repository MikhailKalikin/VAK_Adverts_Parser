import csv
import json
import re
import threading
import webbrowser
from datetime import datetime

import requests
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


API_URL = "https://vak.gisnauka.ru/api/att/adverts/"


def ru(text):
    return text.encode("utf-8").decode("unicode_escape")


class VakParserApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("VAK Adverts Parser")
        self.option_add("*Font", "{Segoe UI} 10")
        self.geometry("1500x900")
        self.minsize(1200, 700)

        self.results = []
        self.stop_flag = False

        self.create_widgets()

    def create_widgets(self):
        title = ttk.Label(
            self,
            text=ru("\\u041f\\u0430\\u0440\\u0441\\u0435\\u0440 \\u043e\\u0431\\u044a\\u044f\\u0432\\u043b\\u0435\\u043d\\u0438\\u0439 \\u043e \\u0437\\u0430\\u0449\\u0438\\u0442\\u0430\\u0445 \\u0412\\u0410\\u041a"),
            font=("Segoe UI", 22, "bold")
        )
        title.pack(pady=15)

        params = ttk.LabelFrame(self, text=ru("\\u041f\\u0430\\u0440\\u0430\\u043c\\u0435\\u0442\\u0440\\u044b \\u043f\\u043e\\u0438\\u0441\\u043a\\u0430"))
        params.pack(fill="x", padx=15, pady=8)

        ttk.Label(params, text=ru("\\u0424\\u0418\\u041e:")).grid(row=0, column=0, padx=10, pady=8, sticky="w")
        self.name_var = tk.StringVar()
        ttk.Entry(params, textvariable=self.name_var, width=45).grid(row=0, column=1, padx=10, pady=8)

        ttk.Label(params, text=ru("\\u0421\\u043f\\u0435\\u0446\\u0438\\u0430\\u043b\\u044c\\u043d\\u043e\\u0441\\u0442\\u044c:")).grid(row=0, column=2, padx=10, pady=8, sticky="w")
        self.speciality_var = tk.StringVar()
        ttk.Entry(params, textvariable=self.speciality_var, width=30).grid(row=0, column=3, padx=10, pady=8)

        ttk.Label(params, text=ru("\\u0422\\u0438\\u043f \\u0441\\u0442\\u0435\\u043f\\u0435\\u043d\\u0438:")).grid(row=0, column=4, padx=10, pady=8, sticky="w")
        self.degree_var = tk.StringVar(value=ru("\\u041b\\u044e\\u0431\\u0430\\u044f"))

        ttk.Combobox(
            params,
            textvariable=self.degree_var,
            values=[
                ru("\\u041b\\u044e\\u0431\\u0430\\u044f"),
                ru("\\u043a\\u0430\\u043d\\u0434\\u0438\\u0434\\u0430\\u0442\\u0441\\u043a\\u0430\\u044f"),
                ru("\\u0434\\u043e\\u043a\\u0442\\u043e\\u0440\\u0441\\u043a\\u0430\\u044f")
            ],
            state="readonly",
            width=35
        ).grid(row=0, column=5, padx=10, pady=8)

        ttk.Label(params, text=ru("\\u041a\\u043e\\u043b\\u0438\\u0447\\u0435\\u0441\\u0442\\u0432\\u043e \\u0437\\u0430\\u043f\\u0438\\u0441\\u0435\\u0439:")).grid(row=1, column=0, padx=10, pady=8, sticky="w")
        self.limit_var = tk.IntVar(value=30)
        ttk.Spinbox(params, from_=1, to=100, textvariable=self.limit_var, width=43).grid(row=1, column=1, padx=10, pady=8)

        buttons = ttk.Frame(self)
        buttons.pack(fill="x", padx=15, pady=12)

        self.start_button = ttk.Button(buttons, text=ru("\\u041d\\u0430\\u0447\\u0430\\u0442\\u044c \\u043f\\u043e\\u0438\\u0441\\u043a"), command=self.start_search)
        self.start_button.pack(side="left", padx=5, ipadx=40)

        self.stop_button = ttk.Button(buttons, text=ru("\\u0421\\u0442\\u043e\\u043f"), command=self.stop_search, state="disabled")
        self.stop_button.pack(side="left", padx=5, ipadx=40)

        ttk.Button(buttons, text=ru("\\u041e\\u0447\\u0438\\u0441\\u0442\\u0438\\u0442\\u044c"), command=self.clear_table).pack(side="left", padx=5, ipadx=40)
        ttk.Button(buttons, text=ru("\\u042d\\u043a\\u0441\\u043f\\u043e\\u0440\\u0442 \\u0432 CSV"), command=self.export_csv).pack(side="left", padx=5, ipadx=40)
        ttk.Button(buttons, text=ru("\\u041e\\u0442\\u043a\\u0440\\u044b\\u0442\\u044c \\u0441\\u0441\\u044b\\u043b\\u043a\\u0443"), command=self.open_selected_url).pack(side="left", padx=5, ipadx=40)

        self.table_box = ttk.LabelFrame(self, text=ru("\\u0420\\u0435\\u0437\\u0443\\u043b\\u044c\\u0442\\u0430\\u0442\\u044b: 0 \\u0437\\u0430\\u043f\\u0438\\u0441\\u0435\\u0439"))
        self.table_box.pack(fill="both", expand=True, padx=15, pady=8)

        columns = ("num", "date", "name", "theme", "speciality", "degree", "organization", "url")
        self.table = ttk.Treeview(self.table_box, columns=columns, show="headings")

        headings = {
            "num": ru("\\u2116"),
            "date": ru("\\u0414\\u0430\\u0442\\u0430 \\u0437\\u0430\\u0449\\u0438\\u0442\\u044b"),
            "name": ru("\\u0424\\u0418\\u041e"),
            "theme": ru("\\u0422\\u0435\\u043c\\u0430 \\u0434\\u0438\\u0441\\u0441\\u0435\\u0440\\u0442\\u0430\\u0446\\u0438\\u0438"),
            "speciality": ru("\\u0421\\u043f\\u0435\\u0446\\u0438\\u0430\\u043b\\u044c\\u043d\\u043e\\u0441\\u0442\\u044c"),
            "degree": ru("\\u0422\\u0438\\u043f \\u0441\\u0442\\u0435\\u043f\\u0435\\u043d\\u0438"),
            "organization": ru("\\u041e\\u0440\\u0433\\u0430\\u043d\\u0438\\u0437\\u0430\\u0446\\u0438\\u044f"),
            "url": ru("\\u0421\\u0441\\u044b\\u043b\\u043a\\u0430")
        }

        widths = {
            "num": 50,
            "date": 120,
            "name": 240,
            "theme": 450,
            "speciality": 150,
            "degree": 150,
            "organization": 220,
            "url": 300
        }

        for col in columns:
            self.table.heading(col, text=headings[col])
            self.table.column(col, width=widths[col], anchor="w")

        y_scroll = ttk.Scrollbar(self.table_box, orient="vertical", command=self.table.yview)
        x_scroll = ttk.Scrollbar(self.table_box, orient="horizontal", command=self.table.xview)

        self.table.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        self.table.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")

        self.table_box.rowconfigure(0, weight=1)
        self.table_box.columnconfigure(0, weight=1)

        self.table.bind("<Double-1>", lambda event: self.open_selected_url())

        self.status_var = tk.StringVar(value=ru("\\u0413\\u043e\\u0442\\u043e\\u0432\\u043e"))
        ttk.Label(self, textvariable=self.status_var, relief="sunken", anchor="w").pack(fill="x", padx=15, pady=8)

    def start_search(self):
        self.stop_flag = False
        self.clear_table()
        self.start_button.config(state="disabled")
        self.stop_button.config(state="normal")
        self.status_var.set(ru("\\u0417\\u0430\\u0433\\u0440\\u0443\\u0436\\u0430\\u044e \\u0434\\u0430\\u043d\\u043d\\u044b\\u0435 \\u0412\\u0410\\u041a \\u0447\\u0435\\u0440\\u0435\\u0437 API..."))

        thread = threading.Thread(target=self.search_worker, daemon=True)
        thread.start()

    def stop_search(self):
        self.stop_flag = True
        self.status_var.set(ru("\\u041e\\u0441\\u0442\\u0430\\u043d\\u043e\\u0432\\u043a\\u0430..."))

    def search_worker(self):
        try:
            rows = self.load_defenses_api()
            self.after(0, lambda: self.show_results(rows))
        except Exception as error:
            self.after(0, lambda: messagebox.showerror(ru("\\u041e\\u0448\\u0438\\u0431\\u043a\\u0430"), str(error)))
            self.after(0, lambda: self.status_var.set(ru("\\u041e\\u0448\\u0438\\u0431\\u043a\\u0430 \\u0437\\u0430\\u0433\\u0440\\u0443\\u0437\\u043a\\u0438")))
        finally:
            self.after(0, lambda: self.start_button.config(state="normal"))
            self.after(0, lambda: self.stop_button.config(state="disabled"))

    def load_defenses_api(self):
        limit = int(self.limit_var.get())
        page_size = min(max(limit, 10), 100)

        response = requests.get(
            API_URL,
            params={
                "page": 1,
                "pageSize": page_size,
                "is_pilot": "false"
            },
            timeout=30,
            verify=False
        )

        response.raise_for_status()
        data = response.json()

        with open("debug_vak_api.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        items = data.get("results", [])
        rows = []

        for item in items:
            row = self.normalize_item(item)
            if self.matches_filters(row):
                rows.append(row)

        rows = self.sort_by_date(rows)
        return rows[:limit]

    def normalize_item(self, item):
        item_id = item.get("id", "")

        return {
            "date": self.clean_date(item.get("date_defend", "")),
            "name": str(item.get("fio", "")).strip(),
            "theme": str(item.get("dissertation_name", "")).strip(),
            "speciality": self.extract_speciality(str(item)),
            "degree": self.extract_degree(str(item)),
            "organization": "",
            "url": f"https://vak.gisnauka.ru/adverts-list/advert/{item_id}" if item_id else "https://vak.gisnauka.ru/adverts-list/advert",
            "raw": str(item)
        }

    def clean_date(self, value):
        value = str(value).strip()

        match = re.search(r"(\\d{4})-(\\d{2})-(\\d{2})", value)
        if match:
            return f"{match.group(3)}.{match.group(2)}.{match.group(1)}"

        return value

    def matches_filters(self, row):
        name_filter = self.name_var.get().strip().lower()
        speciality_filter = self.speciality_var.get().strip()
        degree_filter = self.degree_var.get().strip().lower()
        any_degree = ru("\\u043b\\u044e\\u0431\\u0430\\u044f")

        text = " ".join(str(v) for v in row.values()).lower()

        if name_filter and name_filter not in text:
            return False

        if speciality_filter and speciality_filter not in text:
            return False

        if degree_filter and degree_filter != any_degree and degree_filter not in text:
            return False

        return True

    def extract_speciality(self, text):
        match = re.search(r"\\b\\d+\\.\\d+\\.\\d+\\b", text)
        return match.group(0) if match else ""

    def extract_degree(self, text):
        lower = text.lower()

        if ru("\\u0434\\u043e\\u043a\\u0442\\u043e\\u0440") in lower:
            return ru("\\u0434\\u043e\\u043a\\u0442\\u043e\\u0440\\u0441\\u043a\\u0430\\u044f")

        if ru("\\u043a\\u0430\\u043d\\u0434\\u0438\\u0434\\u0430\\u0442") in lower:
            return ru("\\u043a\\u0430\\u043d\\u0434\\u0438\\u0434\\u0430\\u0442\\u0441\\u043a\\u0430\\u044f")

        return ""

    def sort_by_date(self, rows):
        def key(row):
            try:
                return datetime.strptime(row.get("date", ""), "%d.%m.%Y")
            except Exception:
                return datetime.max

        return sorted(rows, key=key, reverse=True)

    def show_results(self, rows):
        self.clear_table()
        self.results = rows

        for i, row in enumerate(rows, start=1):
            self.table.insert(
                "",
                "end",
                iid=str(i - 1),
                values=(
                    i,
                    row.get("date", ""),
                    row.get("name", ""),
                    row.get("theme", ""),
                    row.get("speciality", ""),
                    row.get("degree", ""),
                    row.get("organization", ""),
                    row.get("url", "")
                )
            )

        self.table_box.config(text=ru("\\u0420\\u0435\\u0437\\u0443\\u043b\\u044c\\u0442\\u0430\\u0442\\u044b: ") + str(len(rows)) + ru(" \\u0437\\u0430\\u043f\\u0438\\u0441\\u0435\\u0439"))
        self.status_var.set(ru("\\u0413\\u043e\\u0442\\u043e\\u0432\\u043e. \\u041d\\u0430\\u0439\\u0434\\u0435\\u043d\\u043e \\u0437\\u0430\\u043f\\u0438\\u0441\\u0435\\u0439: ") + str(len(rows)))

    def clear_table(self):
        for item in self.table.get_children():
            self.table.delete(item)

        self.results = []
        self.table_box.config(text=ru("\\u0420\\u0435\\u0437\\u0443\\u043b\\u044c\\u0442\\u0430\\u0442\\u044b: 0 \\u0437\\u0430\\u043f\\u0438\\u0441\\u0435\\u0439"))
        self.status_var.set(ru("\\u0413\\u043e\\u0442\\u043e\\u0432\\u043e"))

    def get_selected_row(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                ru("\\u041d\\u0435\\u0442 \\u0432\\u044b\\u0431\\u043e\\u0440\\u0430"),
                ru("\\u0412\\u044b\\u0431\\u0435\\u0440\\u0438\\u0442\\u0435 \\u0441\\u0442\\u0440\\u043e\\u043a\\u0443 \\u0432 \\u0442\\u0430\\u0431\\u043b\\u0438\\u0446\\u0435.")
            )
            return None

        return self.results[int(selected[0])]

    def open_selected_url(self):
        row = self.get_selected_row()

        if row and row.get("url"):
            webbrowser.open(row["url"])
        else:
            messagebox.showwarning(
                ru("\\u041d\\u0435\\u0442 \\u0441\\u0441\\u044b\\u043b\\u043a\\u0438"),
                ru("\\u0423 \\u0432\\u044b\\u0431\\u0440\\u0430\\u043d\\u043d\\u043e\\u0439 \\u0441\\u0442\\u0440\\u043e\\u043a\\u0438 \\u043d\\u0435\\u0442 \\u0441\\u0441\\u044b\\u043b\\u043a\\u0438.")
            )

    def export_csv(self):
        if not self.results:
            messagebox.showwarning(
                ru("\\u041d\\u0435\\u0442 \\u0434\\u0430\\u043d\\u043d\\u044b\\u0445"),
                ru("\\u0421\\u043d\\u0430\\u0447\\u0430\\u043b\\u0430 \\u0432\\u044b\\u043f\\u043e\\u043b\\u043d\\u0438\\u0442\\u0435 \\u043f\\u043e\\u0438\\u0441\\u043a.")
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV file", "*.csv")],
            initialfile="vak_adverts_results.csv"
        )

        if not path:
            return

        with open(path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["date", "name", "theme", "speciality", "degree", "organization", "url"],
                delimiter=";"
            )
            writer.writeheader()
            writer.writerows(self.results)

        messagebox.showinfo(
            ru("\\u0413\\u043e\\u0442\\u043e\\u0432\\u043e"),
            ru("\\u0424\\u0430\\u0439\\u043b \\u0441\\u043e\\u0445\\u0440\\u0430\\u043d\\u0451\\u043d:\\n") + path
        )