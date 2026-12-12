# Learn Django, Step by Step

A beginner-friendly guide to **backend engineering with Django**. No experience needed. If you can read simple English and type commands, you can follow along.

> Written while learning. Each lesson has a short explanation, the commands to run, and a practice task.

---

## Table of Contents

1. [What is a backend? (Explained like you're five)](#1-what-is-a-backend-explained-like-youre-five)
2. [What is Django?](#2-what-is-django)
3. [The Big Picture](#3-the-big-picture)
4. [What happens when you open a web page?](#4-what-happens-when-you-open-a-web-page)
5. [Package managers: pip, venv, pipx, pipenv, uv, poetry and more](#5-package-managers)
6. [Lesson 1: Project, app, view and URL](#lesson-1-project-app-view-and-url)
7. [Lesson 2: Templates](#lesson-2-templates)
8. [Lesson 3: Models and migrations](#lesson-3-models-and-migrations)
9. [A first taste of the ORM](#a-first-taste-of-the-orm)
10. [Lesson 4: The Django ORM in depth](#lesson-4-the-django-orm-in-depth)
11. [Seeding data (seeders)](#seeding-data-seeders)
12. [Common errors and fixes](#common-errors-and-fixes)
13. [Glossary](#glossary)
14. [Checklist and roadmap](#checklist-and-roadmap)

---

## 1. What is a backend? (Explained like you're five)

Imagine a **restaurant**.

- You (the customer) sit at a table and ask for food. You never walk into the kitchen.
- The **waiter** takes your order to the kitchen.
- The **kitchen** cooks it, using ingredients from the **pantry**.
- The waiter brings the plate back, nicely arranged.

A website works the same way:

| Restaurant | Website |
|---|---|
| Customer | Your **browser** (Chrome, Safari...) |
| Asking for food | Typing an address or clicking a link (a **request**) |
| Front door and guard | The **server** and **middleware** (they check who comes in) |
| Menu / receptionist | **URLs**, which decide where each request goes |
| Waiter and chef | The **view**, the code that does the work |
| Pantry / fridge | The **database** (where information is stored) |
| Plate presentation | The **template** (how the page looks) |
| The finished dish | The **response** (the page you see) |

The **frontend** is the dining room, the part you see and touch.
The **backend** is the kitchen and pantry, the part that works behind the scenes.

**Backend engineering** is building that kitchen so it is fast, safe and organized. **Django** is a ready-made kitchen: the stoves, fridges and recipe books are already there, so you only cook your own dishes.

---

## 2. What is Django?

**Django** is a **Python framework** for building websites and web apps.

A *framework* is a box of ready-made tools. Instead of building everything from scratch, you get:

- A way to **handle URLs and requests**
- A **database layer** (the ORM), so you can talk to a database using Python
- An **admin panel**, a free control room for managing your data
- **User login and permissions**
- **Security protections** against common attacks
- A **template system** for building HTML pages

Django is used by large products such as Instagram and Pinterest.

---

## 3. The Big Picture

Django splits a website into four main parts:

1. **Model**: your data. Database tables written as Python classes.
2. **View**: the logic that handles a request.
3. **Template**: the HTML that the user sees.
4. **URLconf**: maps each URL to a view.

(Django's own name for this is **MTV**: Model, Template, View. It is very close to the well-known MVC pattern.)

A request flows like this:

```
URL  →  View  →  Model (if data is needed)  →  Template  →  Response
```

A **project** is the whole website.
An **app** is one feature inside it (for example `blog`, `shop`, `accounts`).
One project can have many apps.

---

## 4. What happens when you open a web page?

When a browser asks Django for a page, the request travels through these stages:

1. **Server (ASGI or WSGI)**: the front door. It receives the raw request and hands it to Django.
2. **Request middleware**: the gatekeeper. It checks security, sessions and logins before the request goes deeper.
3. **URL routing** (`urls.py`): finds which view should handle this address.
4. **View** (`views.py`): runs your logic. If it needs data, it asks the **model / ORM**, which talks to the **database**. It can then fill in a **template** to build HTML.
5. **Response middleware**: can adjust the response on the way out (headers, compression and so on).
6. **Server → Browser**: the response is sent back and you see the page.

```
Browser → Server → Request middleware → URL routing → View ⇄ (Model ⇄ Database)
                                                         ↓
                                                     Template
                                                         ↓
Browser ← Server ← Response middleware ←──────────── Response
```

The template is not a separate stage after the view. The view calls it (through `render()`) while building the response.

---

## 5. Package managers

### Why do we need them?

Python projects use **packages**: code written by other people (like Django). A **package manager** downloads and tracks them.

A **virtual environment** is a private box for one project's packages. Without it, every project on your computer shares the same packages, and versions clash. *One project, one box.*

Many tools exist. They solve overlapping problems, and **any of them works with Django**. Django does not care how it was installed.

### Quick comparison

| Tool | What it does | Dependency file | Creates virtualenv for you? |
|---|---|---|---|
| **pip** | Installs packages (comes with Python) | `requirements.txt` (by hand) | No |
| **venv** | Creates virtual environments (comes with Python) | none | Yes, that is its only job |
| **pipx** | Installs **command-line tools** in isolation (not project dependencies) | none | Yes, one per tool |
| **pipenv** | pip + venv in one, with a lock file | `Pipfile`, `Pipfile.lock` | Yes |
| **poetry** | Dependencies, virtualenv, building and publishing | `pyproject.toml`, `poetry.lock` | Yes |
| **uv** | Very fast all-in-one tool (written in Rust), also manages Python versions | `pyproject.toml`, `uv.lock` | Yes |
| **pdm** | Modern manager built on `pyproject.toml` standards | `pyproject.toml`, `pdm.lock` | Yes |
| **conda** | Manages Python **and** non-Python software (popular in data science) | `environment.yml` | Yes (called environments) |

**Lock file**: a file that records the *exact* version of every package, so everyone gets an identical setup. Always commit it to git.

### Start a Django project with each tool

In every recipe the result is the same: a Django project called `config` in the current folder, with the dev server running at http://127.0.0.1:8000.

#### Option A: `pip` + `venv` (built in, no extra install)

```bash
mkdir mysite && cd mysite
python -m venv venv

# Activate it
source venv/bin/activate          # macOS / Linux
venv\Scripts\activate             # Windows

pip install django
pip freeze > requirements.txt     # save the package list

django-admin startproject config .
python manage.py runserver
```

On another machine: create a venv, activate it, then `pip install -r requirements.txt`.
To leave the environment: `deactivate`.

#### Option B: `pipx` (for tools, not project dependencies)

`pipx` is made for installing **applications** you run from the terminal (like `pipenv`, `poetry` or `uv` themselves). It is **not** a place to keep your project's Django. You can use it two ways:

```bash
# 1) Install the other tools safely
pipx install pipenv
pipx install poetry

# 2) Run Django's project starter once, without installing Django permanently
pipx run --spec django django-admin startproject config .
```

After step 2 you still need a real environment for the project (use any option here to install Django into it).

#### Option C: `pipenv` (used in this repo)

```bash
mkdir mysite && cd mysite
pip install pipenv                # or: pipx install pipenv

pipenv install django             # creates the virtualenv and the Pipfile
pipenv shell                      # enter the environment

django-admin startproject config .
python manage.py runserver
```

Useful pipenv commands:

```bash
pipenv run python manage.py runserver   # run one command without entering the shell
pipenv install <package>                # add a package
pipenv uninstall <package>              # remove a package
pipenv install                          # install everything listed in the Pipfile
pipenv --venv                           # show where the virtualenv lives
exit                                    # leave the pipenv shell
```

Commit both `Pipfile` and `Pipfile.lock`. You do **not** need to run `source venv/bin/activate` as well, because `pipenv shell` already activates the environment.

#### Option D: `poetry`

```bash
pipx install poetry               # or follow poetry's official installer

mkdir mysite && cd mysite
poetry init --no-interaction      # creates pyproject.toml
poetry add django                 # creates the virtualenv and installs Django

poetry run django-admin startproject config .
poetry run python manage.py runserver
```

Poetry does not activate a shell by default in recent versions, so the simplest habit is to put `poetry run` in front of commands. Commit `pyproject.toml` and `poetry.lock`.
On another machine: `poetry install`.

#### Option E: `uv`

```bash
pip install uv                    # or: pipx install uv, or the official installer script

mkdir mysite && cd mysite
uv init                           # creates pyproject.toml
uv add django                     # creates .venv and installs Django

uv run django-admin startproject config .
uv run python manage.py runserver
```

`uv run` automatically uses the project's environment, so there is nothing to activate. Commit `pyproject.toml` and `uv.lock`.
On another machine: `uv sync`.

#### Option F: `pdm`

```bash
pipx install pdm

mkdir mysite && cd mysite
pdm init                          # answer the prompts
pdm add django

pdm run django-admin startproject config .
pdm run python manage.py runserver
```

On another machine: `pdm install`.

#### Option G: `conda`

```bash
conda create -n mysite python=3.12
conda activate mysite

pip install django                # or: conda install django

mkdir mysite && cd mysite
django-admin startproject config .
python manage.py runserver
```

To save the environment: `conda env export > environment.yml`.

### Which one should I choose?

- **Brand new to Python?** Use `pip` + `venv`. It teaches the basics and is always available.
- **Want one simple tool with a lock file?** `pipenv` (what this repo uses).
- **Want the fastest, most modern workflow?** `uv`.
- **Building libraries you will publish?** `poetry`.
- **Doing data science with non-Python libraries?** `conda`.

Pick one per project and stick with it. **Do not mix them in the same project.**

### Git tip: what NOT to commit

Create a `.gitignore` file containing at least:

```
venv/
.venv/
__pycache__/
*.pyc
db.sqlite3
.env
```

---

## Lesson 1: Project, app, view and URL

### Step 1: Set up the environment

Using pipenv:

```bash
mkdir mysite && cd mysite
pip3 install pipenv
pipenv install django
pipenv shell
```

(Prefer another tool? See [Package managers](#5-package-managers).)

### Step 2: Create the project

```bash
django-admin startproject <your-project> .
```

The dot `.` means "create it right here". You get a `manage.py` file and a folder with `settings.py`, `urls.py` and others.

### Step 3: Start the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000. You should see Django's welcome page. Stop the server with `Ctrl + C`.

### Step 4: Create an app

A **project** is the whole website. An **app** is one feature inside it.

```bash
python manage.py startapp <your-app>
```

(Use `python manage.py startapp`, not `django-admin startapp`, so the app is created inside your project.)

### Step 5: Register the app

Django only knows about apps listed in `<your-project>/settings.py`:

```python
INSTALLED_APPS = [
    # ...the existing entries stay here
    "your-app",
]
```

### Step 6: Write a view

A **view** is a function that takes a request and returns a response. In `<your-app>/views.py`:

```python
from django.http import HttpResponse

def say_hello(request):
    return HttpResponse("Hello World !!")
```

### Step 7: Connect a URL to the view

Create `<your-app>/urls.py`:

```python
from django.urls import path
from . import views

urlpatterns = [
    path("hello/", views.say_hello, name="hello"),
]
```

Note `views` (plural). `name="hello"` gives the URL a nickname you can use later in templates.

### Step 8: Connect the app's URLs to the project

In `<your-project>/urls.py`, import `include()` and add your app:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("your-path/", include("<your-app>.urls")),
]
```

Now visit `http://127.0.0.1:8000/your-path/hello/`. The two paths join: `your-path/` + `hello/`.

**Why two URL files?** The project file is the main reception desk. Each app has its own small desk. This keeps big projects tidy.

### Practice

Add an `/about/` page that shows a sentence about you.

---

## Lesson 2: Templates

A **template** is an HTML file with holes in it. Django fills the holes with data from your view.

- `{{ variable }}` prints a value
- `{% tag %}` runs logic (conditions, loops, links)

### Where templates live

```
<your-app>/
  templates/
    <your-app>/
      hello.html
```

The folder is called `templates` (with an **s**). The repeated app name inside is a convention that stops two apps with the same file name from clashing.

### A first template with a condition

`<your-app>/templates/<your-app>/hello.html`:

```html
{% if name %}
    <h1>Hello {{ name }}</h1>
{% else %}
    <h1>Hello to the world !!</h1>
{% endif %}
```

### Render it from the view

```python
from django.shortcuts import render

def say_hello(request):
    return render(request, "<your-app>/hello.html", {"name": "mustafa"})
```

`render(request, template, context)` has three parts:

1. the request
2. the template's path
3. the **context**, a **dictionary** of names and values

**The context must be a dict.** The names (keys) are what you use inside the template. Passing a bare list will cause an error because the template would not know what to call it.

### Loops

View:

```python
def tools_list(request):
    context = {"tools": ["Claude", "ChatGPT", "Deepseek", "seedance"]}
    return render(request, "<your-app>/tools.html", context)
```

Template:

```html
<ul>
    {% for tool in tools %}
        <li>{{ tool }}</li>
    {% empty %}
        <li>Nothing here yet.</li>
    {% endfor %}
</ul>
```

`{% empty %}` runs when the list has no items.

### Filters

A filter changes a value. Use a pipe `|`:

```html
{{ name|upper }}
{{ text|truncatewords:10 }}
{{ created_at|date:"d M Y" }}
{{ value|default:"N/A" }}
{{ tools|length }}
```

### Template inheritance (do not repeat yourself)

Most pages share a header and navigation. Put those in one **base** template and let the other pages extend it.

`base.html` (a layout, not a page):

```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My Site{% endblock %}</title>
</head>
<body>
    <nav>
        <a href="{% url 'hello' %}">Hello</a> |
        <a href="{% url 'tools' %}">Tools</a>
    </nav>

    {% block content %}{% endblock %}
</body>
</html>
```

A child page, `tools.html`:

```html
{% extends "base.html" %}

{% block title %}Tools{% endblock %}

{% block content %}
    <h1>AI Tools</h1>
    <ul>
        {% for tool in tools %}
            <li>{{ tool }}</li>
        {% endfor %}
    </ul>
{% endblock %}
```

- `{% block name %}` marks a hole that child pages can fill.
- `{% extends %}` says "start from this layout".
- `{% url 'name' %}` builds a link from the URL's `name=`. If you change the path later, links do not break.

Your view renders the **child** (`tools.html`), never the base itself.

### Practice

1. Create `base.html` with a navigation bar.
2. Make two pages that extend it.
3. Link them using `{% url %}`.

---

## Lesson 3: Models and migrations

A **model** is a Python class that describes a **database table**.
A **migration** is a Python file with the **instructions** for creating or changing that table.

```
models.py  →  makemigrations  →  migration file  →  migrate  →  real table
 (design)      (write the plan)     (the plan)       (run it)    (database)
```

### Define a model

`<your-app>/models.py`:

```python
from django.db import models

class Tool(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
```

- The class is the **table**. Each attribute is a **column**.
- Django adds an `id` primary key automatically.
- `__str__` controls how an object is shown (in the shell and admin).

Common field types:

| Field | Stores |
|---|---|
| `CharField(max_length=...)` | short text |
| `TextField()` | long text |
| `IntegerField()` | whole numbers |
| `DecimalField(max_digits=..., decimal_places=...)` | exact decimals (prices) |
| `BooleanField()` | True / False |
| `DateTimeField()` | date and time |
| `EmailField()` | email text |

### Create and apply migrations

```bash
python manage.py makemigrations     # write the plan (creates files in migrations/)
python manage.py migrate            # run the plan (creates or changes real tables)
```

- `makemigrations` **writes** migration files. They are plain Python, so you can open and read them.
- `migrate` **applies** them to the database (SQLite by default, so nothing extra to install).
- **Every time you change a model, run both commands again.**

### Show database data on a page

```python
from django.shortcuts import render
from .models import Tool

def tools_list(request):
    tools = Tool.objects.all()
    return render(request, "<your-app>/tools.html", {"tools": tools})
```

In the template use `{{ tool.name }}` to show a column.

### Practice

Create a model for something you like (books, movies, recipes), add a few rows, and list them on a page.

---

## A first taste of the ORM

**ORM** = **O**bject-**R**elational **M**apper. It lets you work with database tables using Python instead of writing SQL. Every model gets a manager called `objects`.

```python
from <your-app>.models import Tool

Tool.objects.create(name="Claude")          # INSERT a row
Tool.objects.all()                          # every row
Tool.objects.filter(name="Claude")          # rows that match
Tool.objects.get(id=1)                      # exactly one row (error if none or many)
Tool.objects.count()                        # how many rows
```

You can try these quickly in the interactive shell:

```bash
python manage.py shell
```

The shell is optional. It is only a sandbox for testing queries without building a page.

> Lesson 4 goes much deeper into the ORM. Relationships (`ForeignKey`, `ManyToManyField`), aggregation and performance come in later lessons.

---

## Lesson 4: The Django ORM in depth

The **ORM** lets you read and change the database with Python. You write `Tool.objects.filter(...)`, and Django turns it into SQL for you.

Every model has a manager, `objects`. Every query starts there. Most queries return a **QuerySet**: a list-like object holding the matching rows.

### Step 0: Add two fields to practice with

So we have numbers and booleans to filter on, update the model:

```python
class Tool(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    rating = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
```

Then run `makemigrations` and `migrate`. The `default=` matters: existing rows need a value for the new columns.

Practicing in the shell (`python manage.py shell`) gives instant feedback. You can also put queries in a view.

### Reading data

```python
Tool.objects.all()                       # every row
Tool.objects.get(id=1)                   # exactly one row
Tool.objects.first()                     # first row, or None
Tool.objects.last()                      # last row, or None
Tool.objects.count()                     # how many rows
Tool.objects.filter(rating=5).exists()   # True / False
```

**`get()` is strict.** It raises `Tool.DoesNotExist` if nothing matches, and `MultipleObjectsReturned` if more than one does. In a view, `get_object_or_404(Tool, id=1)` (from `django.shortcuts`) turns the missing case into a proper 404 page.

### Filtering with lookups

Use two underscores to say *how* to compare:

```python
Tool.objects.filter(name="Claude")             # exact match
Tool.objects.filter(name__iexact="claude")     # exact, ignoring case
Tool.objects.filter(name__icontains="gpt")     # contains, ignoring case
Tool.objects.filter(name__startswith="C")      # starts with
Tool.objects.filter(rating__gt=3)              # greater than
Tool.objects.filter(rating__gte=3)             # greater than or equal
Tool.objects.filter(rating__lt=3)              # less than
Tool.objects.filter(rating__range=(2, 4))      # between 2 and 4
Tool.objects.filter(id__in=[1, 2, 3])          # in a list
Tool.objects.filter(description__isnull=True)  # is NULL
Tool.objects.exclude(is_active=False)          # everything except these
```

### Combining conditions

**AND**: put several conditions in one call, or chain calls:

```python
Tool.objects.filter(is_active=True, rating__gte=4)
Tool.objects.filter(is_active=True).filter(rating__gte=4)   # same result
```

**OR** and **NOT** need `Q` objects:

```python
from django.db.models import Q

Tool.objects.filter(Q(name__icontains="cl") | Q(rating__gte=5))   # OR
Tool.objects.filter(~Q(is_active=False))                          # NOT
Tool.objects.filter(Q(is_active=True) & Q(rating__gt=2))          # AND
```

### Ordering and slicing

```python
Tool.objects.order_by("name")                  # A to Z
Tool.objects.order_by("-created_at")           # newest first (minus = descending)
Tool.objects.order_by("-rating", "name")       # by rating, then by name
Tool.objects.order_by("-rating")[:3]           # top 3 (becomes SQL LIMIT)
Tool.objects.all()[5:10]                       # rows 6 to 10
```

Negative indexing (`[-1]`) is not supported on QuerySets. Reverse the order and take `[0]`, or use `.last()`.

### Creating

```python
# Way 1: create in one step
Tool.objects.create(name="Gemini", rating=4)

# Way 2: build, then save
tool = Tool(name="Perplexity", rating=3)
tool.save()

# Many at once (one query, much faster)
Tool.objects.bulk_create([
    Tool(name="A"),
    Tool(name="B"),
])

# Create only if it does not exist
tool, created = Tool.objects.get_or_create(name="Claude", defaults={"rating": 5})
```

### Updating

```python
# One object: change it, then save
tool = Tool.objects.get(name="Claude")
tool.rating = 5
tool.save()

# Many rows in one query
Tool.objects.filter(rating=0).update(is_active=False)    # returns how many rows changed
```

`save()` works on one object and runs model logic. `update()` goes straight to the database for many rows and skips `save()`.

### Deleting

```python
tool = Tool.objects.get(id=1)
tool.delete()

Tool.objects.filter(is_active=False).delete()   # delete many
```

Be careful: `Tool.objects.all().delete()` empties the whole table.

### QuerySets are lazy

This is one of the most important ideas in the ORM:

```python
qs = Tool.objects.filter(is_active=True)   # no database query yet
qs = qs.order_by("-rating")                # still none
qs = qs[:5]                                # still none

for tool in qs:                            # NOW the query runs, once
    print(tool.name)
```

Django builds the query step by step and only hits the database when it needs the results: looping, `list(qs)`, `len(qs)`, printing, or showing it in a template. So `filter().order_by()[:5]` becomes **one** SQL query, not three.

To see the SQL Django will run:

```python
print(Tool.objects.filter(rating__gt=3).query)
```

### Getting less than the whole object

```python
Tool.objects.values("name", "rating")        # list of dicts
Tool.objects.values_list("name", flat=True)  # plain list of names
```

Use these when you only need a few columns, not full model objects.

### Using the ORM in views

```python
from django.shortcuts import render, get_object_or_404
from .models import Tool

def tools_list(request):
    tools = Tool.objects.filter(is_active=True).order_by("-rating")
    return render(request, "tools.html", {"tools": tools})

def tool_detail(request, tool_id):
    tool = get_object_or_404(Tool, id=tool_id)
    return render(request, "tool_detail.html", {"tool": tool})
```

For the detail page, add a URL that captures the id from the address:

```python
path("tools/<int:tool_id>/", views.tool_detail, name="tool_detail"),
```

In a template, link to it with `{% url 'tool_detail' tool.id %}`.

### ORM cheat sheet

| I want to... | Code |
|---|---|
| All rows | `.all()` |
| One row | `.get(id=1)` |
| Matching rows | `.filter(...)` |
| Everything except | `.exclude(...)` |
| Sort | `.order_by("-field")` |
| First N | `[:N]` |
| Count | `.count()` |
| Exists? | `.exists()` |
| Add | `.create(...)` |
| Change | `obj.save()` or `.update(...)` |
| Remove | `.delete()` |
| OR / NOT | `Q(...) \| Q(...)`, `~Q(...)` |

### Practice

1. Add `rating` and `is_active`, migrate, and add 8 to 10 tools with different values.
2. In the shell, write queries for:
   - active tools with a rating of 4 or more
   - tools whose name contains "a" (ignoring case)
   - the 3 newest tools
   - tools that are inactive **or** have rating 0
3. Turn two of those into pages that list the results.
4. Print one query's SQL with `.query` and read it.
5. Build the detail page above, with a link from each tool in the list.

---

## Seeding data (seeders)

**Seeding** means filling your database with starter or fake data, so you do not have to type it in by hand every time. If you have used Laravel or Rails, you may know "seeders" from there. Django has **no built-in command called seeder**, but it has several equivalents.

### Ways to seed data in Django

| Method | Best for |
|---|---|
| **Custom management command** | Most cases: a script you run with `python manage.py seed` |
| **Fixtures** (JSON files) with `loaddata` / `dumpdata` | Fixed starter data like countries or categories |
| **Data migrations** | Data the app *must* have to work, applied along with the schema |
| **Faker / factory_boy** (third-party packages) | Large amounts of realistic fake data for testing |
| **`manage.py shell`** | Quick one-off experiments |

### Option 1: A management command (most common)

Create this structure inside your app. The `__init__.py` files are required.

```
<your-app>/
  management/
    __init__.py
    commands/
      __init__.py
      seed.py
```

`seed.py`:

```python
from django.core.management.base import BaseCommand
from <your-app>.models import Tool

class Command(BaseCommand):
    help = "Add starter tools to the database"

    def handle(self, *args, **options):
        names = ["Claude", "ChatGPT", "Deepseek", "seedance"]
        for name in names:
            tool, created = Tool.objects.get_or_create(name=name)
            if created:
                self.stdout.write(f"Added {name}")
        self.stdout.write(self.style.SUCCESS("Seeding done"))
```

Run it:

```bash
python manage.py seed
```

`get_or_create` only adds a row if it does not exist yet, so you can run the seeder many times without creating duplicates.

### Option 2: Fixtures

Export existing data to a file, and load it back later:

```bash
python manage.py dumpdata <your-app>.Tool --indent 2 > tools.json
python manage.py loaddata tools.json
```

This is handy for sharing the same starter data across machines or teammates.

### Option 3: Fake data with Faker

Install it as a development-only package:

```bash
pipenv install faker --dev        # pip: pip install faker
```

```python
from faker import Faker
from <your-app>.models import Tool

fake = Faker()

for _ in range(50):
    Tool.objects.create(name=fake.word(), description=fake.sentence())
```

Put this inside a management command to get a repeatable "fill with 50 fake rows" seeder.

### Which should I use?

- **Learning and testing:** a management command, with Faker if you want lots of rows.
- **Reference data the app needs to run:** fixtures or a data migration.
- **Never** seed fake data into a production database.

---

## Common errors and fixes

| Error | Usual cause | Fix |
|---|---|---|
| `TemplateDoesNotExist` | Template in the wrong folder, or the app is not in `INSTALLED_APPS` | Check the path `<app>/templates/<app>/file.html` and register the app |
| `ModuleNotFoundError: No module named 'django'` | Environment not activated | `pipenv shell` (or activate your tool's environment) |
| `NameError: name 'view' is not defined` | Typo: `view` instead of `views` | Use `views.say_hello` |
| `page not found (404)` | URL path does not match | Check both `urls.py` files and the trailing `/` |
| `no such table` | Migrations not applied | `makemigrations` then `migrate` |
| Changes to a model do nothing | Forgot to migrate | Run both migration commands |
| `render()` error about context | Passed a list instead of a dict | Use `{"name": value}` |
| Template shows nothing | Key name in the template differs from the dict key | Make them match exactly |
| `django-admin startapp` put the app in the wrong place | Used `django-admin` instead of `manage.py` | Use `python manage.py startapp <name>` |

---

## Glossary

| Word | Simple meaning |
|---|---|
| **Backend** | The behind-the-scenes part of a website (logic and data) |
| **Frontend** | The part you see and click |
| **Framework** | A toolbox of ready-made code |
| **Request** | The browser asking for something |
| **Response** | What the server sends back |
| **Server** | A program that waits for requests and answers them |
| **Middleware** | Checkpoints that every request and response passes through |
| **Project** | The whole Django website |
| **App** | One feature inside the project |
| **View** | A function that handles a request and returns a response |
| **URLconf** | The map from URLs to views |
| **Template** | An HTML file with placeholders |
| **Context** | The dictionary of data sent to a template |
| **Model** | A Python class that describes a database table |
| **Migration** | A file with instructions to build or change a table |
| **ORM** | Lets you use the database with Python instead of SQL |
| **QuerySet** | A list-like result of an ORM query (lazy: runs only when needed) |
| **Lookup** | A double-underscore comparison like `rating__gte=3` |
| **Q object** | Lets you combine ORM conditions with OR and NOT |
| **Seeding** | Filling the database with starter or fake data |
| **Fixture** | A file (often JSON) holding data to load into the database |
| **Management command** | A custom `python manage.py <name>` command you write |
| **Database** | Where information is stored permanently |
| **Virtual environment** | A private box of packages for one project |
| **Package** | Code written by others that you can install |
| **Lock file** | A file that records exact package versions |

---

## Checklist and roadmap

### Done

- [x] Understand project, app, view and URLconf
- [x] Set up an environment (pipenv) and run the server
- [x] Create an app and register it in `INSTALLED_APPS`
- [x] Write views and connect URLs with `include()`
- [x] Render templates with `render()` and a context dict
- [x] Use `{% if %}`, `{% for %}` and filters
- [x] Template inheritance with `{% extends %}` and `{% block %}`
- [x] Define models and run `makemigrations` and `migrate`
- [x] Show database data on a page
- [x] Basic ORM queries
- [x] Seeding data (management commands, fixtures, Faker)
- [x] ORM in depth: lookups, `Q` objects, ordering, slicing, create, update, delete, lazy QuerySets

### Coming next

- [ ] Model relationships (`ForeignKey`, `ManyToManyField`)
- [ ] ORM aggregation (`Count`, `Avg`) and the N+1 query problem
- [ ] The admin panel
- [ ] Static files (CSS, images)
- [ ] Forms
- [ ] User login and registration
- [ ] A complete mini project (blog or to-do app)
- [ ] REST APIs
- [ ] Deployment

---

Found a mistake or want to add something? Open an issue or a pull request.