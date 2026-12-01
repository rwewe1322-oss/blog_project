# Blog Project (Django)

 👉**Live Demo:** https://blog-project.de2.netrun.io/

Полноценный блог на Django с возможностью создания, редактирования и удаления постов.

## Стек технологий
*   **Backend:** Python 3.12, Django
*   **База данных:** SQLite (для демо), PostgreSQL (локально)
*   **Frontend:** HTML, Bootstrap 5
*   **Деплой:** Netrun (Docker, Gunicorn)
*   **Тестирование:** pytest

## Что реализовано
-   **CRUD:** Создание, чтение и удаление постов.
-   **Пагинация:** Разбивка постов по 5 штук на страницу.
-   **Валидация:** Формы защищены от пустых полей.
-   **Docker:** Проект контейнеризирован (если у тебя есть Dockerfile).
-   **Деплой:** Настроены `ALLOWED_HOSTS` и `CSRF_TRUSTED_ORIGINS`.

## Как запустить локально
1. Клонируйте репозиторий: `git clone ...`
2. Создайте виртуальное окружение: `python -m venv venv`
3. Активируйте: `source venv/bin/activate` (или `venv\Scripts\activate` для Windows)
4. Установите зависимости: `pip install -r requirements.txt`
5. Примените миграции: `python manage.py migrate`
6. Запустите: `python manage.py runserver`
