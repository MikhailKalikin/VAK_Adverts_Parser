# VAK Adverts Parser

**VAK Adverts Parser** — консольный Bash-парсер открытых объявлений о защитах диссертаций с официального портала ВАК.

**VAK Adverts Parser** is a command-line Bash parser for public dissertation defense announcements from the official VAK portal.

---

## Содержание

- [Описание на русском](#описание-на-русском)
    - [Назначение](#назначение)
    - [Источник данных](#источник-данных)
    - [Используемый endpoint](#используемый-endpoint)
    - [Параметры endpoint](#параметры-endpoint)
    - [Пример HTTP-запроса](#пример-http-запроса)
    - [Пример JSON-ответа](#пример-json-ответа)
    - [Поля JSON-ответа](#поля-json-ответа)
    - [Возможности скрипта](#возможности-скрипта)
    - [Требования](#требования)
    - [Установка](#установка)
    - [Использование](#использование)
    - [Ключи запуска](#ключи-запуска)
    - [Доступные отрасли науки](#доступные-отрасли-науки)
    - [Формат вывода](#формат-вывода)
    - [Примеры запуска](#примеры-запуска)
    - [Ограничения](#ограничения)
    - [Правовой и технический статус](#правовой-и-технический-статус)
- [English Description](#english-description)
    - [Purpose](#purpose)
    - [Data Source](#data-source)
    - [Endpoint Used](#endpoint-used)
    - [Endpoint Parameters](#endpoint-parameters)
    - [HTTP Request Example](#http-request-example)
    - [JSON Response Example](#json-response-example)
    - [JSON Response Fields](#json-response-fields)
    - [Script Features](#script-features)
    - [Requirements](#requirements)
    - [Installation](#installation)
    - [Usage](#usage)
    - [CLI Options](#cli-options)
    - [Available Science Branches](#available-science-branches)
    - [Output Format](#output-format)
    - [Run Examples](#run-examples)
    - [Limitations](#limitations)
    - [Legal and Technical Notice](#legal-and-technical-notice)
- [License](#license)

---

# Описание на русском

## Назначение

`VAK Adverts Parser` предназначен для получения списка объявлений о защитах диссертаций с официального портала Высшей аттестационной комиссии.

Скрипт позволяет выполнять фильтрацию по следующим параметрам:

- отрасль науки;
- паспорт научной специальности;
- тип диссертации;
- полное ФИО соискателя, опционально.

Скрипт использует только открытую часть портала ВАК. Авторизация через ЕСИА, личные кабинеты и закрытые API не используются.

---

## Источник данных

Открытый раздел портала ВАК:

```text
https://vak.gisnauka.ru/adverts-list/advert
```

Раздел содержит публичные объявления о защитах диссертаций.

---

## Используемый endpoint

Скрипт обращается к открытому endpoint портала ВАК:

```text
https://vak.gisnauka.ru/api/att/adverts/
```

Полный пример URL:

```text
https://vak.gisnauka.ru/api/att/adverts/?page=1&pageSize=50&branch=05&specialty=2.3.5.&dissertation_type=1&is_pilot=false
```

---

## Параметры endpoint

| Параметр | Назначение | Пример |
|---|---|---|
| `page` | Номер страницы результата | `1` |
| `pageSize` | Количество записей на странице | `50` |
| `branch` | Код отрасли науки | `05` |
| `specialty` | Код научной специальности | `2.3.5.` |
| `dissertation_type` | Тип диссертации | `1` |
| `is_pilot` | Признак пилотного режима | `false` |

### Значения `dissertation_type`

| Значение | Тип диссертации |
|---|---|
| `1` | Кандидатская |
| `2` | Докторская |

### Пример соответствия фильтров

Для фильтров:

```text
Отрасль науки: Технические науки
Специальность: 2.3.5.
Тип диссертации: Кандидатская
```

используется запрос:

```text
branch=05
specialty=2.3.5.
dissertation_type=1
is_pilot=false
```

---

## Пример HTTP-запроса

Пример запроса через `curl`:

```bash
curl -k -sS --http1.1 --connect-timeout 10 --max-time 30 -L \
  'https://vak.gisnauka.ru/api/att/adverts/?page=1&pageSize=10&branch=05&specialty=2.3.5.&dissertation_type=1&is_pilot=false' \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Referer: https://vak.gisnauka.ru/' \
  -H 'User-Agent: Mozilla/5.0'
```

Пример с форматированием через `jq`:

```bash
curl -k -sS --http1.1 --connect-timeout 10 --max-time 30 -L \
  'https://vak.gisnauka.ru/api/att/adverts/?page=1&pageSize=10&branch=05&specialty=2.3.5.&dissertation_type=1&is_pilot=false' \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Referer: https://vak.gisnauka.ru/' \
  -H 'User-Agent: Mozilla/5.0' \
| jq
```

---

## Пример JSON-ответа

Пример ответа endpoint:

```json
{
  "count": 76,
  "next": "http://fisgna-service.prod-minobr-fisgna-common1.apps.k8s.prod.pd46.sol.mtp/api/att/adverts/?branch=05&dissertation_type=1&is_pilot=false&page=2&pageSize=10&specialty=2.3.5.",
  "previous": null,
  "results": [
    {
      "id": "7bb24812-150d-4bd1-9a29-5fc9e89ef3eb",
      "old_id": "184156",
      "date_defend": "2026-06-16",
      "fio": "Федоткин Алексей Сергеевич",
      "dissertation_name": "Исследование и разработка программного обеспечения специализированной СУБД для многослойных печатных плат вычислительных комплексов",
      "is_pilot": false
    },
    {
      "id": "678798e8-d937-4e8d-b0ab-135c50bc53d7",
      "old_id": "184012",
      "date_defend": "2026-06-04",
      "fio": "Московский Антон Дмитриевич",
      "dissertation_name": "Методы и алгоритмы распознавания сцен для задач глобальной локализации мобильных роботов",
      "is_pilot": false
    }
  ]
}
```

---

## Поля JSON-ответа

### Верхний уровень ответа

| Поле | Назначение |
|---|---|
| `count` | Общее количество найденных записей |
| `next` | Ссылка на следующую страницу результата |
| `previous` | Ссылка на предыдущую страницу результата |
| `results` | Массив объявлений |

### Поля объекта `results`

| Поле | Назначение |
|---|---|
| `id` | Уникальный идентификатор объявления |
| `old_id` | Старый идентификатор записи |
| `date_defend` | Дата защиты |
| `fio` | ФИО соискателя |
| `dissertation_name` | Наименование диссертации |
| `is_pilot` | Признак пилотного режима |

### Формирование ссылки на карточку объявления

Endpoint возвращает поле:

```text
id
```

На его основе формируется ссылка на карточку объявления:

```text
https://vak.gisnauka.ru/adverts-list/advert-card/<id>
```

Пример:

```text
https://vak.gisnauka.ru/adverts-list/advert-card/7bb24812-150d-4bd1-9a29-5fc9e89ef3eb
```

---

## Возможности скрипта

Скрипт выполняет следующие действия:

- формирует HTTP-запрос к endpoint ВАК;
- передает параметры фильтрации;
- получает JSON-ответ;
- обрабатывает массив `results`;
- автоматически проходит по страницам результата;
- формирует ссылку на карточку объявления;
- выводит результат в текстовом формате;
- опционально фильтрует записи по полному ФИО;
- выводит кликабельную ссылку в терминалах, поддерживающих OSC 8.

---

## Требования

Для работы нужны:

- Bash;
- curl;
- jq.

---

## Установка зависимостей

### macOS

```bash
brew install curl jq
```

На macOS рекомендуется использовать `curl` из Homebrew, так как системный `curl` может некорректно работать с TLS портала ВАК.

Проверить версию Homebrew curl:

```bash
/opt/homebrew/opt/curl/bin/curl -V
```

Для Intel Mac путь может быть таким:

```bash
/usr/local/opt/curl/bin/curl -V
```

### Linux

```bash
sudo apt update
sudo apt install jq curl -y
```

---

## Установка

Клонировать репозиторий:

```bash
git clone https://github.com/MikhailKalikin/VAK_Adverts_Parser.git
cd VAK_Adverts_Parser
```

Сделать скрипт исполняемым:

```bash
chmod +x vak_adverts.sh
```

---

## Использование

Показать справку:

```bash
./vak_adverts.sh -help
```

Также доступны варианты:

```bash
./vak_adverts.sh -h
./vak_adverts.sh --help
```

---

## Ключи запуска

### Обязательные ключи

| Ключ | Назначение | Значение в запросе |
|---|---|---|
| `-tech` | Технические науки | `branch=05` |
| `-2.3.5` | Паспорт специальности | `specialty=2.3.5.` |
| `-kan` | Кандидатская диссертация | `dissertation_type=1` |
| `-doc` | Докторская диссертация | `dissertation_type=2` |

Для запуска необходимо указать:

1. отрасль науки;
2. паспорт специальности;
3. тип диссертации.

Пример:

```bash
./vak_adverts.sh -2.3.5 -tech -kan
```

### Опциональные ключи

| Ключ | Назначение |
|---|---|
| `-fio "Фамилия Имя Отчество"` | Строгий фильтр по полному ФИО |
| `-page-size N` | Количество записей на одной странице запроса |
| `-h`, `-help`, `--help` | Вывод справки |

---

## Доступные отрасли науки

| Ключ | Отрасль науки | Код ВАК |
|---|---|---|
| `-phys` | Физико-математические науки | `01` |
| `-chem` | Химические науки | `02` |
| `-bio` | Биологические науки | `03` |
| `-geo` | Географические науки | `04` |
| `-tech` | Технические науки | `05` |
| `-agro` | Сельскохозяйственные науки | `06` |
| `-hist` | Исторические науки | `07` |
| `-econ` | Экономические науки | `08` |
| `-phil` | Филологические науки | `10` |
| `-law` | Юридические науки | `12` |
| `-ped` | Педагогические науки | `13` |
| `-med` | Медицинские науки | `14` |
| `-pharm` | Фармацевтические науки | `15` |
| `-vet` | Ветеринарные науки | `16` |
| `-art` | Искусствоведение | `17` |
| `-psych` | Психологические науки | `19` |
| `-soc` | Социологические науки | `22` |
| `-polit` | Политические науки | `23` |
| `-cult` | Культурология | `24` |
| `-theology` | Теология | `26` |

---

## Формат вывода

Скрипт выводит данные в формате:

```text
дата защиты | ФИО | наименование диссертации | ссылка на карточку
```

Пример:

```text
2021-12-17 | Николаев Дмитрий Александрович | Математическое и программное обеспечение параллельного и распределенного управления многоузловым мониторингом объектов многоканальной системы | https://vak.gisnauka.ru/adverts-list/advert-card/dc270525-2922-4a4c-a6e7-bfb51fb2beb4
```

---

## Примеры запуска

### Все кандидатские диссертации по специальности 2.3.5, технические науки

```bash
./vak_adverts.sh -2.3.5 -tech -kan
```

### Поиск по полному ФИО

```bash
./vak_adverts.sh -2.3.5 -tech -kan -fio "Николаев Дмитрий Александрович"
```

### Докторские диссертации по специальности 2.3.5

```bash
./vak_adverts.sh -2.3.5 -tech -doc
```

### Увеличение размера страницы запроса

```bash
./vak_adverts.sh -2.3.5 -tech -kan -page-size 100
```

### Сохранение результата в файл

```bash
./vak_adverts.sh -2.3.5 -tech -kan > vak_adverts_list.txt
```

---

## Ограничения

- используется только открытая часть портала ВАК;
- авторизация через ЕСИА не выполняется;
- закрытые модули ФИС ГНА не используются;
- скрипт не обращается к личным кабинетам;
- скрипт не обходит ограничения доступа;
- структура endpoint может измениться со стороны портала ВАК;
- при изменении структуры JSON-ответа может потребоваться обновление скрипта;
- на macOS системный `curl` может выдавать TLS-ошибки, поэтому рекомендуется Homebrew-версия `curl`.

---

## Правовой и технический статус

Скрипт предназначен для работы с публично доступными данными раздела объявлений о защитах.

Скрипт:

- не использует авторизацию через ЕСИА;
- не выполняет действия от имени пользователя;
- не использует закрытые API;
- не обращается к личным кабинетам;
- не изменяет данные на стороне портала ВАК;
- выполняет только чтение публично доступной информации.

---

# English Description

## Purpose

`VAK Adverts Parser` is intended for retrieving dissertation defense announcements from the official VAK portal.

The script supports filtering by the following parameters:

- science branch;
- scientific specialty code;
- dissertation type;
- applicant full name, optional.

Only the public part of the VAK portal is used. ESIA authentication, personal accounts, and private APIs are not used.

---

## Data Source

Public VAK portal section:

```text
https://vak.gisnauka.ru/adverts-list/advert
```

This section contains public dissertation defense announcements.

---

## Endpoint Used

The script uses the following public VAK endpoint:

```text
https://vak.gisnauka.ru/api/att/adverts/
```

Full URL example:

```text
https://vak.gisnauka.ru/api/att/adverts/?page=1&pageSize=50&branch=05&specialty=2.3.5.&dissertation_type=1&is_pilot=false
```

---

## Endpoint Parameters

| Parameter | Description | Example |
|---|---|---|
| `page` | Result page number | `1` |
| `pageSize` | Number of records per page | `50` |
| `branch` | Science branch code | `05` |
| `specialty` | Scientific specialty code | `2.3.5.` |
| `dissertation_type` | Dissertation type | `1` |
| `is_pilot` | Pilot mode flag | `false` |

### `dissertation_type` values

| Value | Dissertation type |
|---|---|
| `1` | Candidate dissertation |
| `2` | Doctoral dissertation |

### Filter mapping example

For the following filters:

```text
Science branch: Technical sciences
Specialty: 2.3.5.
Dissertation type: Candidate dissertation
```

the request uses:

```text
branch=05
specialty=2.3.5.
dissertation_type=1
is_pilot=false
```

---

## HTTP Request Example

Example request with `curl`:

```bash
curl -k -sS --http1.1 --connect-timeout 10 --max-time 30 -L \
  'https://vak.gisnauka.ru/api/att/adverts/?page=1&pageSize=10&branch=05&specialty=2.3.5.&dissertation_type=1&is_pilot=false' \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Referer: https://vak.gisnauka.ru/' \
  -H 'User-Agent: Mozilla/5.0'
```

Example with `jq` formatting:

```bash
curl -k -sS --http1.1 --connect-timeout 10 --max-time 30 -L \
  'https://vak.gisnauka.ru/api/att/adverts/?page=1&pageSize=10&branch=05&specialty=2.3.5.&dissertation_type=1&is_pilot=false' \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Referer: https://vak.gisnauka.ru/' \
  -H 'User-Agent: Mozilla/5.0' \
| jq
```

---

## JSON Response Example

Example endpoint response:

```json
{
  "count": 76,
  "next": "http://fisgna-service.prod-minobr-fisgna-common1.apps.k8s.prod.pd46.sol.mtp/api/att/adverts/?branch=05&dissertation_type=1&is_pilot=false&page=2&pageSize=10&specialty=2.3.5.",
  "previous": null,
  "results": [
    {
      "id": "7bb24812-150d-4bd1-9a29-5fc9e89ef3eb",
      "old_id": "184156",
      "date_defend": "2026-06-16",
      "fio": "Федоткин Алексей Сергеевич",
      "dissertation_name": "Исследование и разработка программного обеспечения специализированной СУБД для многослойных печатных плат вычислительных комплексов",
      "is_pilot": false
    },
    {
      "id": "678798e8-d937-4e8d-b0ab-135c50bc53d7",
      "old_id": "184012",
      "date_defend": "2026-06-04",
      "fio": "Московский Антон Дмитриевич",
      "dissertation_name": "Методы и алгоритмы распознавания сцен для задач глобальной локализации мобильных роботов",
      "is_pilot": false
    }
  ]
}
```

---

## JSON Response Fields

### Top-level fields

| Field | Description |
|---|---|
| `count` | Total number of matching records |
| `next` | URL of the next result page |
| `previous` | URL of the previous result page |
| `results` | Array of advert records |

### `results` object fields

| Field | Description |
|---|---|
| `id` | Unique advert identifier |
| `old_id` | Legacy record identifier |
| `date_defend` | Defense date |
| `fio` | Applicant full name |
| `dissertation_name` | Dissertation title |
| `is_pilot` | Pilot mode flag |

### Advert card URL generation

The endpoint returns the field:

```text
id
```

The advert card URL is generated as:

```text
https://vak.gisnauka.ru/adverts-list/advert-card/<id>
```

Example:

```text
https://vak.gisnauka.ru/adverts-list/advert-card/7bb24812-150d-4bd1-9a29-5fc9e89ef3eb
```

---

## Script Features

The script performs the following operations:

- builds an HTTP request to the VAK endpoint;
- passes filtering parameters;
- receives a JSON response;
- processes the `results` array;
- automatically iterates through result pages;
- generates advert card URLs;
- prints results in a plain text format;
- optionally filters records by exact full applicant name;
- prints clickable links in terminals that support OSC 8.

---

## Requirements

The following tools are required:

- Bash;
- curl;
- jq.

---

## Installing Dependencies

### macOS

```bash
brew install curl jq
```

On macOS, it is recommended to use Homebrew `curl`, because the system `curl` may have TLS issues with the VAK portal.

Check Homebrew curl version:

```bash
/opt/homebrew/opt/curl/bin/curl -V
```

For Intel Mac, the path may be:

```bash
/usr/local/opt/curl/bin/curl -V
```

### Linux

```bash
sudo apt update
sudo apt install jq curl -y
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/MikhailKalikin/VAK_Adverts_Parser.git
cd VAK_Adverts_Parser
```

Make the script executable:

```bash
chmod +x vak_adverts.sh
```

---

## Usage

Show help:

```bash
./vak_adverts.sh -help
```

Also supported:

```bash
./vak_adverts.sh -h
./vak_adverts.sh --help
```

---

## CLI Options

### Required options

| Option | Description | Request value |
|---|---|---|
| `-tech` | Technical sciences | `branch=05` |
| `-2.3.5` | Scientific specialty code | `specialty=2.3.5.` |
| `-kan` | Candidate dissertation | `dissertation_type=1` |
| `-doc` | Doctoral dissertation | `dissertation_type=2` |

To run the script, you must specify:

1. science branch;
2. scientific specialty code;
3. dissertation type.

Example:

```bash
./vak_adverts.sh -2.3.5 -tech -kan
```

### Optional options

| Option | Description |
|---|---|
| `-fio "Last Name First Name Patronymic"` | Exact full-name filter |
| `-page-size N` | Number of records per request page |
| `-h`, `-help`, `--help` | Show help |

---

## Available Science Branches

| Option | Science branch | VAK code |
|---|---|---|
| `-phys` | Physical and mathematical sciences | `01` |
| `-chem` | Chemical sciences | `02` |
| `-bio` | Biological sciences | `03` |
| `-geo` | Geographical sciences | `04` |
| `-tech` | Technical sciences | `05` |
| `-agro` | Agricultural sciences | `06` |
| `-hist` | Historical sciences | `07` |
| `-econ` | Economic sciences | `08` |
| `-phil` | Philological sciences | `10` |
| `-law` | Legal sciences | `12` |
| `-ped` | Pedagogical sciences | `13` |
| `-med` | Medical sciences | `14` |
| `-pharm` | Pharmaceutical sciences | `15` |
| `-vet` | Veterinary sciences | `16` |
| `-art` | Art history | `17` |
| `-psych` | Psychological sciences | `19` |
| `-soc` | Sociological sciences | `22` |
| `-polit` | Political sciences | `23` |
| `-cult` | Cultural studies | `24` |
| `-theology` | Theology | `26` |

---

## Output Format

The script prints data in the following format:

```text
defense date | full name | dissertation title | advert card URL
```

Example:

```text
2021-12-17 | Николаев Дмитрий Александрович | Математическое и программное обеспечение параллельного и распределенного управления многоузловым мониторингом объектов многоканальной системы | https://vak.gisnauka.ru/adverts-list/advert-card/dc270525-2922-4a4c-a6e7-bfb51fb2beb4
```

---

## Run Examples

### All candidate dissertations for specialty 2.3.5, technical sciences

```bash
./vak_adverts.sh -2.3.5 -tech -kan
```

### Search by full applicant name

```bash
./vak_adverts.sh -2.3.5 -tech -kan -fio "Николаев Дмитрий Александрович"
```

### Doctoral dissertations for specialty 2.3.5

```bash
./vak_adverts.sh -2.3.5 -tech -doc
```

### Increase request page size

```bash
./vak_adverts.sh -2.3.5 -tech -kan -page-size 100
```

### Save output to a file

```bash
./vak_adverts.sh -2.3.5 -tech -kan > vak_adverts_list.txt
```

---

## Limitations

- only the public part of the VAK portal is used;
- ESIA authentication is not performed;
- private FIS GNA modules are not used;
- the script does not access personal accounts;
- the script does not bypass access restrictions;
- the endpoint structure may change on the VAK side;
- if the JSON response structure changes, the script may need to be updated;
- on macOS, the system `curl` may produce TLS errors, so Homebrew `curl` is recommended.

---

## Legal and Technical Notice

The script is intended to work with publicly available data from the dissertation defense announcements section.

The script:

- does not use ESIA authentication;
- does not perform actions on behalf of a user;
- does not use private APIs;
- does not access personal accounts;
- does not modify data on the VAK portal side;
- only reads publicly available information.

---

# License
GPL-3.0 license