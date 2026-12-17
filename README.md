# Полотно — онлайн-галерея живописи

Лабораторная работа 2, вариант 14. Фамилия — Hudanov.

В коллекции пять картин. Жанр выбирается в HTML-форме и сохраняется в cookie на 30 дней. У каждой картины есть страница с описанием и ссылкой на музейную запись.

## Запуск в Windows

Откройте Git Bash в папке с `manage.py`. Требуется Python 3.12.

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python manage.py runserver
```

Адрес сайта — http://127.0.0.1:8000/. Для остановки сервера нажмите Ctrl+C.

## Проверка

```bash
python manage.py check
python manage.py test
```

Выберите «Натюрморт», сохраните выбор и обновите страницу. В коллекции останутся две работы. Откройте одну из них и вернитесь к коллекции. Выбор «Все жанры» восстановит полный список.

## Устройство проекта

Данные хранятся в `gallery/data.py`. Форма находится в `gallery/forms.py`, обработчики и cookie — в `gallery/views.py`, маршруты — в `gallery/urls.py`. Шаблоны лежат в `gallery/templates/gallery/`. CSS и изображения находятся в `gallery/static/gallery/`. Миграции не требуются.

Изображения получены из открытой коллекции [Чикагского института искусств](https://www.artic.edu/open-access/open-access-images).
