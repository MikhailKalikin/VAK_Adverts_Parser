#!/usr/bin/env bash

set -euo pipefail

# =========================
# curl selection
# =========================

if [ -x "/opt/homebrew/opt/curl/bin/curl" ]; then
  CURL="/opt/homebrew/opt/curl/bin/curl"
elif [ -x "/usr/local/opt/curl/bin/curl" ]; then
  CURL="/usr/local/opt/curl/bin/curl"
else
  CURL="curl"
fi

# =========================
# base settings
# =========================

BASE_URL="https://vak.gisnauka.ru"
API_URL="${BASE_URL}/api/att/adverts/"

PAGE_SIZE=50
PAGE=1

BRANCH=""
SPECIALTY=""
DISSERTATION_TYPE=""
IS_PILOT="false"
FIO_FILTER=""

# =========================
# helpers
# =========================

usage() {
  cat <<EOF
Использование:
  ./vak_adverts.sh -2.3.5 -tech -kan
  ./vak_adverts.sh -2.3.5 -tech -kan -fio "Николаев Дмитрий Александрович"
  ./vak_adverts.sh -2.3.5 -tech -doc
  ./vak_adverts.sh -2.3.5 -tech -kan -page-size 100

Обязательные параметры:

  -tech
      Отрасль науки: Технические науки.
      Для ВАК передается как branch=05.

  -2.3.5
      Паспорт специальности.
      Например: 2.3.5. Математическое и программное обеспечение вычислительных систем,
      комплексов и компьютерных сетей.
      В запрос ВАК передается как specialty=2.3.5.

  -kan
      Тип диссертации: кандидатская.
      В запрос ВАК передается как dissertation_type=1.

  -doc
      Тип диссертации: докторская.
      В запрос ВАК передается как dissertation_type=2.

Опциональные параметры:

  -fio "Фамилия Имя Отчество"
      Фильтр по полному ФИО.
      Используется строгое совпадение после нормализации пробелов.
      Если параметр не указан, выводятся все найденные записи по отрасли,
      специальности и типу диссертации.

  -page-size N
      Количество записей на одной странице запроса.
      По умолчанию: 50.

  -h, -help, --help
      Показать эту справку.

Доступные отрасли науки:

  -phys
      Физико-математические науки.
      branch=01.

  -chem
      Химические науки.
      branch=02.

  -bio
      Биологические науки.
      branch=03.

  -geo
      Географические науки.
      branch=04.

  -tech
      Технические науки.
      branch=05.

  -agro
      Сельскохозяйственные науки.
      branch=06.

  -hist
      Исторические науки.
      branch=07.

  -econ
      Экономические науки.
      branch=08.

  -phil
      Филологические науки.
      branch=10.

  -law
      Юридические науки.
      branch=12.

  -ped
      Педагогические науки.
      branch=13.

  -med
      Медицинские науки.
      branch=14.

  -pharm
      Фармацевтические науки.
      branch=15.

  -vet
      Ветеринарные науки.
      branch=16.

  -art
      Искусствоведение.
      branch=17.

  -psych
      Психологические науки.
      branch=19.

  -soc
      Социологические науки.
      branch=22.

  -polit
      Политические науки.
      branch=23.

  -cult
      Культурология.
      branch=24.

  -theology
      Теология.
      branch=26.

Формат вывода:

  дата защиты | ФИО | тема диссертации | ссылка на карточку

Пример вывода:

  2021-12-17 | Николаев Дмитрий Александрович | Математическое и программное обеспечение параллельного и распределенного управления многоузловым мониторингом объектов многоканальной системы | https://vak.gisnauka.ru/adverts-list/advert-card/dc270525-2922-4a4c-a6e7-bfb51fb2beb4

Примеры запуска:

  Вывести все кандидатские диссертации по 2.3.5, технические науки:
    ./vak_adverts.sh -2.3.5 -tech -kan

  Найти конкретного человека по полному ФИО:
    ./vak_adverts.sh -2.3.5 -tech -kan -fio "Николаев Дмитрий Александрович"

  Вывести докторские диссертации по 2.3.5:
    ./vak_adverts.sh -2.3.5 -tech -doc

  Увеличить размер страницы:
    ./vak_adverts.sh -2.3.5 -tech -kan -page-size 100

Зависимости:

  Требуется jq.
  macOS:
    brew install jq

  Linux:
    sudo apt install jq -y

  На macOS желательно использовать curl из Homebrew, так как системный curl
  может падать на TLS ВАК.
EOF
}

normalize_specialty() {
  local s="$1"
  s="${s#-}"

  if [[ "$s" != *"." ]]; then
    s="${s}."
  fi

  echo "$s"
}

make_link() {
  local url="$1"
  local text="$2"

  if [[ -t 1 ]]; then
    printf '\033]8;;%s\033\\%s\033]8;;\033\\' "$url" "$text"
  else
    printf '%s' "$url"
  fi
}

normalize_spaces() {
  awk '{$1=$1; print}'
}

# =========================
# args parsing
# =========================

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|-help|--help)
      usage
      exit 0
      ;;

    -tech)
      BRANCH="05"
      shift
      ;;

    -phys)
      BRANCH="01"
      shift
      ;;

    -chem)
      BRANCH="02"
      shift
      ;;

    -bio)
      BRANCH="03"
      shift
      ;;

    -geo)
      BRANCH="04"
      shift
      ;;

    -agro)
      BRANCH="06"
      shift
      ;;

    -hist)
      BRANCH="07"
      shift
      ;;

    -econ)
      BRANCH="08"
      shift
      ;;

    -phil)
      BRANCH="10"
      shift
      ;;

    -law)
      BRANCH="12"
      shift
      ;;

    -ped)
      BRANCH="13"
      shift
      ;;

    -med)
      BRANCH="14"
      shift
      ;;

    -pharm)
      BRANCH="15"
      shift
      ;;

    -vet)
      BRANCH="16"
      shift
      ;;

    -art)
      BRANCH="17"
      shift
      ;;

    -psych)
      BRANCH="19"
      shift
      ;;

    -soc)
      BRANCH="22"
      shift
      ;;

    -polit)
      BRANCH="23"
      shift
      ;;

    -cult)
      BRANCH="24"
      shift
      ;;

    -theology)
      BRANCH="26"
      shift
      ;;

    -kan)
      DISSERTATION_TYPE="1"
      shift
      ;;

    -doc)
      DISSERTATION_TYPE="2"
      shift
      ;;

    -fio)
      if [[ $# -lt 2 ]]; then
        echo "Ошибка: после -fio нужно указать полное ФИО" >&2
        exit 1
      fi
      FIO_FILTER="$2"
      shift 2
      ;;

    -page-size)
      if [[ $# -lt 2 ]]; then
        echo "Ошибка: после -page-size нужно указать число" >&2
        exit 1
      fi

      if ! [[ "$2" =~ ^[0-9]+$ ]]; then
        echo "Ошибка: -page-size должен быть числом" >&2
        exit 1
      fi

      PAGE_SIZE="$2"
      shift 2
      ;;

    -*.*.*)
      SPECIALTY="$(normalize_specialty "$1")"
      shift
      ;;

    *)
      echo "Неизвестный аргумент: $1" >&2
      echo >&2
      echo "Справка:" >&2
      echo "  ./vak_adverts.sh -help" >&2
      exit 1
      ;;
  esac
done

# =========================
# validation
# =========================

if [[ -z "$BRANCH" || -z "$SPECIALTY" || -z "$DISSERTATION_TYPE" ]]; then
  echo "Ошибка: не указаны обязательные параметры." >&2
  echo >&2
  echo "Необходимо указать:" >&2
  echo "  1. Отрасль науки, например: -tech" >&2
  echo "  2. Паспорт специальности, например: -2.3.5" >&2
  echo "  3. Тип диссертации, например: -kan или -doc" >&2
  echo >&2
  echo "Опционально можно указать:" >&2
  echo "  4. Полное ФИО, например:" >&2
  echo "     -fio \"Николаев Дмитрий Александрович\"" >&2
  echo >&2
  echo "Пример:" >&2
  echo "  ./vak_adverts.sh -2.3.5 -tech -kan" >&2
  echo >&2
  echo "Пример с ФИО:" >&2
  echo "  ./vak_adverts.sh -2.3.5 -tech -kan -fio \"Николаев Дмитрий Александрович\"" >&2
  echo >&2
  echo "Справка по всем ключам:" >&2
  echo "  ./vak_adverts.sh -help" >&2
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  echo "Ошибка: не найден jq" >&2
  echo "Установить на macOS: brew install jq" >&2
  echo "Установить на Linux: sudo apt install jq -y" >&2
  exit 1
fi

# =========================
# main loop
# =========================

FOUND=0

while true; do
  TMP_RESPONSE="$(mktemp)"

  HTTP_CODE="$("$CURL" -k -sS --http1.1 \
    --connect-timeout 10 \
    --max-time 30 \
    -w "%{http_code}" \
    -o "$TMP_RESPONSE" \
    -L "${API_URL}?page=${PAGE}&pageSize=${PAGE_SIZE}&branch=${BRANCH}&specialty=${SPECIALTY}&dissertation_type=${DISSERTATION_TYPE}&is_pilot=${IS_PILOT}" \
    -H 'Accept: application/json, text/plain, */*' \
    -H 'Referer: https://vak.gisnauka.ru/' \
    -H 'User-Agent: Mozilla/5.0' || true)"

  if [[ "$HTTP_CODE" != "200" ]]; then
    echo "Ошибка запроса. HTTP_CODE=$HTTP_CODE" >&2
    cat "$TMP_RESPONSE" >&2 || true
    rm -f "$TMP_RESPONSE"
    exit 1
  fi

  if ! jq empty "$TMP_RESPONSE" >/dev/null 2>&1; then
    echo "Ответ не JSON:" >&2
    cat "$TMP_RESPONSE" >&2
    rm -f "$TMP_RESPONSE"
    exit 1
  fi

  ITEMS_COUNT="$(jq '.results | length' "$TMP_RESPONSE")"

  if [[ "$ITEMS_COUNT" -eq 0 ]]; then
    rm -f "$TMP_RESPONSE"
    break
  fi

  while IFS= read -r item; do
    ID="$(echo "$item" | jq -r '.id')"
    DATE_DEFEND="$(echo "$item" | jq -r '.date_defend')"
    FIO="$(echo "$item" | jq -r '.fio')"
    DISSERTATION_NAME="$(echo "$item" | jq -r '.dissertation_name')"

    if [[ -n "$FIO_FILTER" ]]; then
      FIO_NORM="$(echo "$FIO" | normalize_spaces)"
      FIO_FILTER_NORM="$(echo "$FIO_FILTER" | normalize_spaces)"

      if [[ "$FIO_NORM" != "$FIO_FILTER_NORM" ]]; then
        continue
      fi
    fi

    CARD_URL="${BASE_URL}/adverts-list/advert-card/${ID}"
    CARD_LINK="$(make_link "$CARD_URL" "$CARD_URL")"

    echo "${DATE_DEFEND} | ${FIO} | ${DISSERTATION_NAME} | ${CARD_LINK}"

    FOUND=$((FOUND + 1))
  done < <(jq -c '.results[]' "$TMP_RESPONSE")

  HAS_NEXT="$(jq -r '.next != null' "$TMP_RESPONSE")"

  rm -f "$TMP_RESPONSE"

  if [[ "$HAS_NEXT" != "true" ]]; then
    break
  fi

  PAGE=$((PAGE + 1))
  sleep 1
done

if [[ "$FOUND" -eq 0 ]]; then
  if [[ -n "$FIO_FILTER" ]]; then
    echo "Записей не найдено для ФИО: $FIO_FILTER" >&2
  else
    echo "Записей не найдено по заданным фильтрам" >&2
  fi
fi
