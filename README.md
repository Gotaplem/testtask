TestTask

Краткое описание проекта: это Django-проект с REST API для управления событиями и регистрациями пользователей. Подключена документация API через Swagger и Redoc.

Технологии
Python 3.11
Django 5.2.8
Django REST Framework 3.16.1
drf-yasg 1.21.11

Установка и запуск

1.Клонируем репозиторий:
git clone <>
cd testtask
2.Создаем виртуальное окружение и активируем его:
python -m venv venv
Для Windows
venv\Scripts\activate
Для Linux/macOS
source venv/bin/activate
3.Устанавливаем зависимости:
pip install -r requirements.txt
4.Применяем миграции:
python manage.py migrate
5.Запускаем сервер:
python manage.py runserver

После станут доступны:
Swagger UI: http://127.0.0.1:8000/swagger/
Redoc: http://127.0.0.1:8000/redoc/