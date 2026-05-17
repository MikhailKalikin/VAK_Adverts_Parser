# VAK Adverts Parser GUI / Парсер объявлений о защитах ВАК

## Русский

Оконное приложение для Windows на Python, которое получает список объявлений о защитах ВАК через официальный API сайта ВАК.

Проект является развитием идеи репозитория `MikhailKalikin/VAK_Adverts_Parser` и добавляет удобный графический интерфейс.

### Возможности

- загрузка списка ближайших защит ВАК;
- отображение даты защиты, ФИО, темы диссертации;
- фильтр по ФИО;
- фильтр по специальности;
- фильтр по типу степени;
- экспорт результатов в CSV;
- открытие карточки защиты на сайте ВАК;
- работа без Selenium, через JSON/API;
- поддержка Windows.

### Структура проекта


VAK_Adverts_Parser
├── app
│   ├── main.py
│   └── gui
│       └── window.py
├── requirements.txt
├── README.md
└── docs

Установка
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Запуск
python app\main.py
Сборка EXE
pyinstaller --onefile --windowed --name VAK_Adverts_Parser app\main.py

English

A Windows desktop Python application for parsing VAK dissertation defense announcements using the official VAK website API.

This project continues the idea of MikhailKalikin/VAK_Adverts_Parser and adds a graphical user interface.

Features
loads upcoming VAK defense announcements;
displays defense date, applicant name, dissertation title;
search by applicant name;
search by specialty code;
filter by degree type;
export results to CSV;
open defense card on the VAK website;
works through JSON/API without Selenium;
Windows-friendly GUI.
Project structure

VAK_Adverts_Parser
├── app
│   ├── main.py
│   └── gui
│       └── window.py
├── requirements.txt
├── README.md
└── docs

Installation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Run
python app\main.py
Build EXE
pyinstaller --onefile --windowed --name VAK_Adverts_Parser app\main.py
