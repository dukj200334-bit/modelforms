# modelforms — Лабораторная работа №7. Django ModelForms

CRUD-приложение «Сотрудники» (Employee), реализованное на базе `forms.ModelForm`.

## Структура проекта

```
modelforms/
├── manage.py
├── requirements.txt
├── templates/                 # общие шаблоны проекта (TEMPLATES.DIRS)
│   ├── index.html              # форма добавления сотрудника
│   ├── edit.html                # форма редактирования сотрудника
│   └── show.html                # таблица со списком сотрудников
├── modelforms/                  # основной проект
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── employee/                     # приложение CRUD
    ├── models.py                  # модель Employee
    ├── forms.py                    # EmployeeForm (ModelForm)
    ├── views.py                     # emp, show, edit, update, destroy
    ├── admin.py
    ├── static/css/style.css         # стили страниц
    └── migrations/0001_initial.py
```

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate.bat        # Windows
# source .venv/bin/activate       # Linux/macOS

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

## Маршруты

| URL                     | Метод     | Действие                                    |
|--------------------------|-----------|----------------------------------------------|
| /emp                     | GET/POST  | форма добавления нового сотрудника            |
| /show                    | GET       | список всех сотрудников                       |
| /edit/<id>               | GET       | форма редактирования сотрудника                |
| /update/<id>             | POST      | сохранение изменений сотрудника                 |
| /delete/<id>             | GET       | удаление сотрудника                              |

Откройте браузер по адресу `http://127.0.0.1:8000/show`, нажмите
«Add New Record», заполните форму и проверьте добавление, редактирование
и удаление записей.
