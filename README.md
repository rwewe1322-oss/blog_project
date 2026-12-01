Blog Project (Django)

Live Demo: https://blog-project.de2.netrun.io/

Полноценный блог на Django с возможностью создания, редактирования и удаления постов.

Стек: Python, Django, PostgreSQL, Docker, pytest.

Что реализовано:

· CRUD для постов (создание, чтение, обновление, удаление)
· Валидация форм
· Тесты на pytest
· Деплой на хостинг (Netrun)

Как запустить локально:


git clone https://github.com/rwewe1322-oss/blog_project.git
cd blog_project
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
