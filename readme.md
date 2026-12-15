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
11. [Lesson 5: Model relationships](#lesson-5-model-relationships)
12. [Lesson 6: Aggregation and fixing slow queries](#lesson-6-aggregation-and-fixing-slow-queries)
13. [Lesson 7: The admin panel](#lesson-7-the-admin-panel)
14. [Lesson 8: APIs explained, every type](#lesson-8-apis-explained-every-type)
15. [Lesson 9: Building REST APIs with Django REST Framework](#lesson-9-building-rest-apis-with-django-rest-framework)
16. [Lesson 10: Authentication, permissions, pagination, filtering and docs](#lesson-10-authentication-permissions-pagination-filtering-and-docs)
17. [Lesson 11: Connecting a React or Next.js frontend](#lesson-11-connecting-a-react-or-nextjs-frontend)
18. [Seeding data (seeders)](#seeding-data-seeders)
19. [Common errors and fixes](#common-errors-and-fixes)
20. [Glossary](#glossary)
21. [Checklist and roadmap](#checklist-and-roadmap)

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

## Lesson 5: Model relationships

Real data is connected. A tool belongs to a category, a book has an author, an order has many items. Django has three relationship types.

> The diagrams in this lesson are written in **Mermaid**, which GitHub draws automatically when you view this file. If a diagram shows up as plain code in your editor, view it on GitHub or use a Mermaid preview extension.

### The three types at a glance

| Type | Meaning | Example | Field |
|---|---|---|---|
| **One-to-many** | Many rows point to one row | Many tools belong to one category | `ForeignKey` |
| **Many-to-many** | Many on both sides | A tool has many tags, a tag is on many tools | `ManyToManyField` |
| **One-to-one** | Exactly one on each side | A tool has one detail page record | `OneToOneField` |

**Think of a library.** A category is the *shelf label* (each book sits on one shelf). Tags are *stickers* (a book can carry many stickers, and each sticker can be on many books).

### The whole picture (our example)

```mermaid
erDiagram
    CATEGORY |o--o{ TOOL : "has many"
    TOOL }o--o{ TAG : "has many"
    TOOL |o--o| TOOLDETAIL : "has one"

    CATEGORY {
        int id PK
        string name
    }
    TOOL {
        int id PK
        string name
        int rating
        boolean is_active
        int category_id FK
    }
    TAG {
        int id PK
        string name
    }
    TOOLDETAIL {
        int id PK
        string website
        int tool_id FK
    }
```

How to read the lines: the symbols at each end tell you *how many*. `o{` means "zero or many", `|o` means "zero or one". So one category has zero or many tools, and each tool has zero or one category.

### 1. ForeignKey (one-to-many)

The `ForeignKey` goes on the **"many" side**. One category has many tools, so the key lives on `Tool`.

```python
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Tool(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    rating = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="tools",
    )

    def __str__(self):
        return self.name
```

Define `Category` **before** `Tool`, or refer to it by string: `ForeignKey("Category", ...)`.

Behind the scenes, Django adds a column called `category_id` to the tool table. That column holds the id of the category row.

**What the tables look like:**

`Category` table

| id | name |
|---|---|
| 1 | Chat |
| 2 | Video |

`Tool` table

| id | name | category_id |
|---|---|---|
| 1 | Claude | **1** |
| 2 | ChatGPT | **1** |
| 3 | Deepseek | **1** |
| 4 | seedance | **2** |

Each tool stores just a number that points to a row in the other table.

```mermaid
flowchart LR
    T1["Tool: Claude<br/>category_id = 1"] --> C1["Category 1: Chat"]
    T2["Tool: ChatGPT<br/>category_id = 1"] --> C1
    T3["Tool: Deepseek<br/>category_id = 1"] --> C1
    T4["Tool: seedance<br/>category_id = 2"] --> C2["Category 2: Video"]
```

**Migrating:** the tool table already has rows. A new *required* column would have no value for them, so we use `null=True` for now. Then run `makemigrations` and `migrate`.

#### Going forward and going backward

```mermaid
flowchart LR
    T["Tool"] -- "tool.category" --> C["Category"]
    C -- "category.tools.all()" --> T
```

- **Forward** (many to one): `tool.category` gives you one category.
- **Backward** (one to many): `category.tools.all()` gives you all its tools. The name `tools` comes from `related_name`.

#### `on_delete`: what happens when the category is deleted?

This argument is **required**. You choose the behavior:

```mermaid
flowchart TD
    A["Delete a Category"] --> B{"on_delete ?"}
    B -->|CASCADE| C["Its tools are deleted too"]
    B -->|PROTECT| D["Deletion is refused with an error"]
    B -->|SET_NULL| E["Tools are kept, their category becomes empty"]
```

| Option | Effect |
|---|---|
| `CASCADE` | Delete the tools too |
| `PROTECT` | Refuse to delete the category while tools exist |
| `SET_NULL` | Keep the tools, clear their category (needs `null=True`) |
| `SET_DEFAULT` | Set a default value (needs `default=`) |
| `DO_NOTHING` | Do nothing (can break database integrity, so avoid it) |

Think about what makes sense. Deleting a *user* should usually cascade to their posts. Deleting a *category* should not wipe every tool, so `SET_NULL` or `PROTECT` fits better.

#### `related_name`: the way back

It names the reverse link from category to tools. Without it, Django uses the default name `tool_set` (so `category.tool_set.all()`).

#### Using a ForeignKey

```python
chat = Category.objects.create(name="Chat")
video = Category.objects.create(name="Video")

# Create a tool pointing at a category
Tool.objects.create(name="Claude", rating=5, category=chat)

# Or set it later
tool = Tool.objects.get(name="seedance")
tool.category = video
tool.save()
```

Going forward:

```python
tool.category           # the Category object
tool.category.name      # "Video"
tool.category_id        # the raw id number
```

Going backward:

```python
chat.tools.all()                          # every tool in Chat
chat.tools.filter(rating__gte=4)          # filter within them
chat.tools.count()
chat.tools.create(name="Gemini")          # create a tool already linked to chat
```

#### Filtering across a relationship

Use the double underscore again to reach into the other table:

```python
Tool.objects.filter(category__name="Chat")              # by category name
Tool.objects.filter(category__name__icontains="vid")    # with a lookup
Tool.objects.filter(category__isnull=True)              # tools with no category

Category.objects.filter(tools__rating__gte=4).distinct()   # categories having a good tool
```

`distinct()` is needed in the last one, otherwise a category with three good tools would appear three times.

### 2. ManyToManyField

A tool can have many tags, and a tag can be on many tools. A single column cannot hold that, so Django builds a hidden **join table** (also called a through table) that lists each pair.

```python
class Tag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Tool(models.Model):
    # ...the fields from before...
    tags = models.ManyToManyField(Tag, blank=True, related_name="tools")
```

**What the tables look like** (the middle table is created for you):

`Tool`

| id | name |
|---|---|
| 1 | Claude |
| 2 | ChatGPT |

`Tag`

| id | name |
|---|---|
| 1 | fast |
| 2 | free |

`Tool_tags` (the join table)

| tool_id | tag_id |
|---|---|
| 1 | 1 |
| 1 | 2 |
| 2 | 1 |

Read it as: Claude is tagged *fast* and *free*, ChatGPT is tagged *fast*.

```mermaid
flowchart LR
    subgraph Tools
        T1["Claude"]
        T2["ChatGPT"]
    end
    subgraph Tags
        G1["fast"]
        G2["free"]
    end
    T1 --- G1
    T1 --- G2
    T2 --- G1
```

```mermaid
erDiagram
    TOOL ||--o{ TOOL_TAGS : "appears in"
    TAG ||--o{ TOOL_TAGS : "appears in"
    TOOL_TAGS {
        int tool_id FK
        int tag_id FK
    }
```

Migrate, then:

```python
fast = Tag.objects.create(name="fast")
free = Tag.objects.create(name="free")

tool = Tool.objects.get(name="Claude")

tool.tags.add(fast, free)       # link tags
tool.tags.remove(free)          # unlink one
tool.tags.set([fast])           # replace all links with exactly this list
tool.tags.clear()               # remove all links

tool.tags.all()                 # this tool's tags
fast.tools.all()                # every tool with the "fast" tag
Tool.objects.filter(tags__name="fast")
```

You must **save the tool first** before adding tags, because both sides need an id.

### 3. OneToOneField

Like a ForeignKey, but each row can only be linked **once** from each side.

```python
class ToolDetail(models.Model):
    tool = models.OneToOneField(Tool, on_delete=models.CASCADE, related_name="detail")
    website = models.URLField()
```

```python
tool.detail.website
```

A common real-world use is a `Profile` model that extends the built-in `User`.

### Which relationship should I use?

```mermaid
flowchart TD
    Q["How are the two things related?"] --> A{"Can one A have many Bs?"}
    A -->|No| O["OneToOneField"]
    A -->|Yes| B{"Can one B have many As too?"}
    B -->|No| F["ForeignKey on the B model"]
    B -->|Yes| M["ManyToManyField"]
```

Examples: *Category and Tool* is a ForeignKey. *Tool and Tag* is ManyToMany. *User and Profile* is OneToOne.

### Showing relationships in templates

View:

```python
def tools_list(request):
    tools = Tool.objects.filter(is_active=True)
    return render(request, "tools.html", {"tools": tools})
```

Template:

```html
{% for tool in tools %}
    <li>
        {{ tool.name }}
        {% if tool.category %}
            ({{ tool.category.name }})
        {% endif %}
        {% for tag in tool.tags.all %}
            <span>#{{ tag.name }}</span>
        {% endfor %}
    </li>
{% endfor %}
```

There are **no parentheses** after `all` in templates: write `tool.tags.all`.

### A performance warning: the N+1 problem

The loop above runs **one query for the tools, then extra queries for each tool's category and tags**.

```
Without optimization (100 tools):

  1 query   → get the 100 tools
  100 queries → get each tool's category, one by one
  100 queries → get each tool's tags, one by one
  ────────────
  ≈ 201 queries   (slow!)

With select_related and prefetch_related:

  1 query   → tools joined with their categories
  1 query   → all the tags for those tools
  ────────────
  2 queries   (fast!)
```

The fix, which we cover properly in the next lesson:

```python
Tool.objects.select_related("category")       # for ForeignKey / OneToOne (a SQL JOIN)
Tool.objects.prefetch_related("tags")         # for ManyToMany and reverse relations
```

If you use the Django Debug Toolbar, its SQL panel shows the number of queries, so you can watch the count drop.

### Relationships cheat sheet

| I want... | Code |
|---|---|
| Category of a tool | `tool.category` |
| Tools of a category | `category.tools.all()` |
| Tools filtered by category name | `Tool.objects.filter(category__name="Chat")` |
| Add a tag | `tool.tags.add(tag)` |
| A tool's tags | `tool.tags.all()` |
| Tools with a tag | `Tool.objects.filter(tags__name="fast")` |
| Avoid N+1 | `select_related` / `prefetch_related` |

### Practice

1. Add `Category` and the `category` ForeignKey, migrate, and assign your existing tools to two or three categories.
2. Add `Tag` and `tags`, migrate, and tag a few tools.
3. In the shell, write queries for:
   - all tools in one category
   - the category of one tool
   - tools that have a certain tag
   - categories with no tools (hint: `tools__isnull=True`)
4. Show the category and tags next to each tool on your list page.
5. Count the SQL queries (debug toolbar), then add `select_related` and `prefetch_related` and count again.
6. Draw your own Mermaid `erDiagram` for a small project of your choice (for example, a blog with authors, posts and comments).

---

## Lesson 6: Aggregation and fixing slow queries

Two topics in this lesson:

1. **Aggregation:** asking the database to count, add up and average for you.
2. **Performance:** fixing the N+1 problem from Lesson 5.

Import the tools once:

```python
from django.db.models import Count, Avg, Sum, Max, Min, Q, F
```

### `aggregate()`: one answer for the whole table

It collapses many rows into **one dictionary**.

```python
Tool.objects.aggregate(Avg("rating"))
# {'rating__avg': 3.8}

Tool.objects.aggregate(
    average=Avg("rating"),
    best=Max("rating"),
    worst=Min("rating"),
    total=Count("id"),
)
# {'average': 3.8, 'best': 5, 'worst': 1, 'total': 10}
```

Give each result a name (`average=...`), otherwise Django invents one like `rating__avg`. It works after a filter too:

```python
Tool.objects.filter(is_active=True).aggregate(avg=Avg("rating"))
```

`aggregate()` ends the chain: it returns a **dict**, not a QuerySet.

### `annotate()`: an answer for every row

Where `aggregate` gives one answer for everything, `annotate` adds a calculated value to **each row**. This is the "per category" version.

```mermaid
flowchart LR
    R1["Many rows"] -->|aggregate| A1["ONE result<br/>a dict"]
    R2["Many rows"] -->|annotate| A2["Same rows, each with<br/>an extra value"]
```

```python
categories = Category.objects.annotate(tool_count=Count("tools"))

for c in categories:
    print(c.name, c.tool_count)
```

**What happens (sample data):**

`Tool` table

| id | name | category_id |
|---|---|---|
| 1 | Claude | 1 |
| 2 | ChatGPT | 1 |
| 3 | Deepseek | 1 |
| 4 | seedance | 2 |

`Category.objects.annotate(tool_count=Count("tools"))` gives

| id | name | tool_count |
|---|---|---|
| 1 | Chat | **3** |
| 2 | Video | **1** |
| 3 | Music | **0** |

Categories with no tools still appear, with a count of 0.

`tool_count` becomes a real attribute, so you can **filter and sort by it**:

```python
Category.objects.annotate(n=Count("tools")).filter(n__gt=1)       # categories with 2+ tools
Category.objects.annotate(n=Count("tools")).order_by("-n")        # most tools first
```

**About the name inside `Count()`:** it is the *reverse relationship name*. We set `related_name="tools"`, so it is `Count("tools")`. Without a `related_name`, the query name is the lowercase model name: `Count("tool")`.

#### Counting only some related rows

```python
Category.objects.annotate(
    active_tools=Count("tools", filter=Q(tools__is_active=True))
)
```

#### Averages per category

```python
Category.objects.annotate(avg_rating=Avg("tools__rating"))
```

#### Counting two relations at once: add `distinct=True`

If you count two different relations in one query, rows multiply and the numbers come out too big. Fix it with:

```python
Tool.objects.annotate(tag_count=Count("tags", distinct=True))
```

### Grouping with `values()` + `annotate()`

To group rows by a column, call `values()` first:

```python
Tool.objects.values("category__name").annotate(total=Count("id"))
# [{'category__name': 'Chat', 'total': 3}, {'category__name': 'Video', 'total': 1}]
```

Read it as "group by category name, and count each group".

```mermaid
flowchart LR
    subgraph Rows
        T1["Claude - Chat"]
        T2["ChatGPT - Chat"]
        T3["Deepseek - Chat"]
        T4["seedance - Video"]
    end
    T1 --> G1["Group: Chat<br/>total = 3"]
    T2 --> G1
    T3 --> G1
    T4 --> G2["Group: Video<br/>total = 1"]
```

### `F()` expressions: use a column's own value

`F("rating")` means "the current value in the rating column". The calculation happens **inside the database**, which is safer and faster than reading, changing and saving in Python.

```python
Tool.objects.update(rating=F("rating") + 1)           # add 1 to every rating
Tool.objects.filter(rating__gt=F("id"))               # compare two columns
Tool.objects.annotate(double=F("rating") * 2)         # a calculated column
```

### Showing counts in a page

View:

```python
def category_list(request):
    categories = Category.objects.annotate(tool_count=Count("tools")).order_by("-tool_count")
    return render(request, "categories.html", {"categories": categories})
```

Template:

```html
<ul>
{% for category in categories %}
    <li>{{ category.name }}: {{ category.tool_count }} tools</li>
{% endfor %}
</ul>
```

The whole page costs one query, because the count is calculated in the database.

### Fixing the N+1 problem

Here is a loop that looks innocent:

```python
tools = Tool.objects.all()          # 1 query
for tool in tools:
    print(tool.category.name)       # +1 query PER tool
```

With 100 tools that is **101 queries**. Here is the conversation between your view and the database:

```mermaid
sequenceDiagram
    participant V as View
    participant DB as Database
    Note over V,DB: Without select_related (N+1)
    V->>DB: Get all tools
    DB-->>V: tool 1, tool 2, tool 3
    V->>DB: Get category of tool 1
    DB-->>V: Chat
    V->>DB: Get category of tool 2
    DB-->>V: Chat
    V->>DB: Get category of tool 3
    DB-->>V: Video
    Note over V,DB: With select_related (1 query)
    V->>DB: Get all tools JOIN categories
    DB-->>V: tools with their categories
```

#### Measure it first

In the shell:

```python
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as ctx:
    for tool in Tool.objects.all():
        tool.category

print(len(ctx))     # number of queries that ran
```

You can also open the SQL panel in the Django Debug Toolbar on a page.

#### Fix 1: `select_related()` (ForeignKey and OneToOne)

It fetches the related row in the **same query**, using a SQL JOIN.

```python
Tool.objects.select_related("category")
```

You can follow chains with underscores: `select_related("category__parent")`.

#### Fix 2: `prefetch_related()` (ManyToMany and reverse ForeignKey)

A JOIN would multiply rows here, so Django runs **two** queries and joins the results in Python.

```python
Tool.objects.prefetch_related("tags")             # 1 query for tools + 1 for all tags
Category.objects.prefetch_related("tools")        # reverse: all tools for all categories
```

#### Which one should I use?

```mermaid
flowchart TD
    Q["Need related data in a loop?"] --> A{"What kind of relation?"}
    A -->|"ForeignKey going forward<br/>or OneToOne"| S["select_related<br/>one JOIN query"]
    A -->|"ManyToMany<br/>or reverse ForeignKey"| P["prefetch_related<br/>two queries"]
```

#### Use both together

```python
tools = (
    Tool.objects
    .select_related("category")
    .prefetch_related("tags")
    .filter(is_active=True)
)
```

That is about 2 queries in total, no matter how many tools there are.

```
Without optimization (100 tools):          With select_related + prefetch_related:

  1 query    tools                           1 query   tools JOIN categories
  100 queries each tool's category           1 query   all the tags
  100 queries each tool's tags               ────────
  ────────                                   2 queries
  201 queries
```

#### Filtering prefetched data with `Prefetch`

```python
from django.db.models import Prefetch

Category.objects.prefetch_related(
    Prefetch("tools", queryset=Tool.objects.filter(is_active=True))
)
```

#### A gotcha

After you `prefetch_related("tags")`, using `tool.tags.all()` (in code **or** in a template) reuses the loaded data. But calling `tool.tags.filter(...)` or `tool.tags.order_by(...)` makes a **new query** and throws the benefit away. Use `Prefetch(..., queryset=...)` for that instead.

### More habits that save queries

| Instead of | Use | Why |
|---|---|---|
| `len(qs)` | `qs.count()` | The database counts, so no rows are loaded |
| `if qs:` just to check any exist | `qs.exists()` | Stops at the first match |
| Looping to create rows | `bulk_create()` | One query for many inserts |
| Looping to change rows | `qs.update()` | One query for many updates |
| Loading all columns | `.only("name")` or `.values("name")` | Fewer columns |

One exception: if you will loop over the rows anyway, `len(qs)` is fine because the data is loaded once.

### Aggregation and performance cheat sheet

| I want... | Code |
|---|---|
| One total or average for the table | `.aggregate(avg=Avg("rating"))` |
| A count per row | `.annotate(n=Count("tools"))` |
| Group by a column | `.values("col").annotate(n=Count("id"))` |
| Count only some related rows | `Count("tools", filter=Q(...))` |
| Use a column's value in math | `F("rating") + 1` |
| Fix N+1 (ForeignKey) | `.select_related("category")` |
| Fix N+1 (ManyToMany or reverse) | `.prefetch_related("tags")` |
| Filter inside a prefetch | `Prefetch("tools", queryset=...)` |

### Practice

1. Find the average, highest and lowest rating across all tools with one `aggregate()` call.
2. Annotate each category with its tool count, then show the list on a page, sorted by most tools.
3. Find the categories that have **no** tools, using `annotate()` and `filter()`.
4. Group tools by category and count how many are active in each (`filter=Q(...)`).
5. Measure the query count of your tools list page with and without `select_related("category")` and `prefetch_related("tags")`.
6. Use `Tool.objects.update(rating=F("rating") + 1)` on a few filtered rows.
7. Draw a Mermaid diagram of one of your own queries, showing the rows going in and the result coming out.

---

## Lesson 7: The admin panel

Django ships with a **ready-made control room** for your data. Register a model and Django builds pages to list, search, add, edit and delete its rows. You write almost no code.

```mermaid
flowchart LR
    M["models.py<br/>your tables"] --> R["admin.py<br/>register the model"]
    R --> A["/admin/<br/>Django builds the pages"]
    A --> L["List page"]
    A --> AD["Add page"]
    A --> E["Edit page"]
    A --> D["Delete page"]
```

The admin is meant for **you and your staff**, not for ordinary visitors. Public pages (or your React / Next.js frontend) still need your own views or API.

### Check it is switched on

A new project already has these:

- `"django.contrib.admin"` in `INSTALLED_APPS`
- `path("admin/", admin.site.urls)` in `config/urls.py`

### Create your admin account (a superuser)

Make sure you have migrated (the user tables come from Django's built-in apps), then:

```bash
python manage.py migrate
python manage.py createsuperuser
```

It asks for a username, an optional email and a password. The password stays invisible while you type. Then run the server, open http://127.0.0.1:8000/admin/ and log in.

You will see **Users** and **Groups** already. Your own models appear only after you register them.

### Register your models

Open `<your-app>/admin.py`. The simplest version:

```python
from django.contrib import admin
from .models import Category, Tool, Tag

admin.site.register(Category)
admin.site.register(Tool)
admin.site.register(Tag)
```

Refresh the admin and your app appears with all three models. Add a category and a tool from the browser. The row text you see comes from your `__str__` method, which is why we added it earlier.

### Customize with a `ModelAdmin`

A `ModelAdmin` class makes the admin much nicer. Use the `@admin.register` decorator instead of `admin.site.register`:

```python
@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "rating", "is_active", "created_at"]
    list_filter = ["is_active", "category", "tags"]
    search_fields = ["name", "description"]
    ordering = ["-created_at"]
    list_editable = ["rating", "is_active"]
    list_per_page = 20
    readonly_fields = ["created_at"]
    filter_horizontal = ["tags"]
```

Here is where each option shows up on the list page:

```
┌──────────────────────────────────────────────────────────────┐
│  Tools                                      [ Add tool + ]   │
│  [ search_fields: search box ............ ] [Search]         │
│                                                              │
│  Action: [ actions dropdown ▼ ] [Go]       ┌── list_filter ─┐│
│                                            │ By is active   ││
│  ☐ name     category  rating  is_active    │  All / Yes / No││
│  ☐ Claude   Chat      5       ✔            │ By category    ││
│  ☐ ChatGPT  Chat      4       ✔            │  Chat / Video  ││
│  ☐ seedance Video     3       ✘            └────────────────┘│
│    ▲                                                         │
│    └ columns come from list_display                          │
│  rating and is_active are editable here (list_editable)      │
│  Page 1 of 3  (list_per_page)                                │
└──────────────────────────────────────────────────────────────┘
```

| Option | What it does |
|---|---|
| `list_display` | Columns shown in the list page |
| `list_filter` | Filter sidebar on the right |
| `search_fields` | Adds a search box that searches these fields |
| `ordering` | Default sort order |
| `list_editable` | Edit fields right in the list (the first `list_display` column cannot be one) |
| `list_per_page` | Rows per page |
| `readonly_fields` | Shown but not editable (needed to display `auto_now_add` fields) |
| `filter_horizontal` | A friendlier two-box picker for ManyToMany fields |
| `date_hierarchy` | Date drill-down bar, for example `"created_at"` |

For a search that reaches across a relationship, use the double underscore again: `search_fields = ["name", "category__name"]`.

### Control the edit form

```python
class ToolAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Basics", {"fields": ["name", "description", "category"]}),
        ("Status", {"fields": ["rating", "is_active", "tags"]}),
    ]
```

`fieldsets` groups the fields into titled sections. A simpler option is `fields = ["name", "category"]`, which shows only the fields you list, in that order.

### Custom columns

A `list_display` entry can be a method:

```python
@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = ["name", "stars"]

    @admin.display(description="Rating", ordering="rating")
    def stars(self, obj):
        return "★" * obj.rating
```

`ordering="rating"` makes the column sortable by clicking its header.

### Inlines: edit related rows on the same page

On the Category page, you can add and edit that category's tools without leaving it:

```python
class ToolInline(admin.TabularInline):
    model = Tool
    extra = 1          # one blank row ready for a new tool


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]
    inlines = [ToolInline]
```

```mermaid
flowchart TD
    subgraph P["Category page in the admin"]
        F["Category form<br/>name = Chat"]
        subgraph I["ToolInline (tools of this category)"]
            R1["Claude | rating 5"]
            R2["ChatGPT | rating 4"]
            R3["blank row for a new tool"]
        end
        F --> I
    end
```

`TabularInline` shows rows as a compact table. `StackedInline` shows each row as a block, which suits models with many fields.

### Bring in Lesson 6: a count column

Use `annotate` inside the admin so the count costs one query rather than one per row:

```python
from django.db.models import Count

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "tool_count"]
    inlines = [ToolInline]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_tool_count=Count("tools"))

    @admin.display(description="Tools", ordering="_tool_count")
    def tool_count(self, obj):
        return obj._tool_count
```

If `list_display` shows a related field (like `category` on the tool list), avoid N+1 queries with `list_select_related = ["category"]`.

### Custom actions

Actions are the "do something to the selected rows" dropdown on the list page:

```python
@admin.action(description="Mark selected tools as inactive")
def make_inactive(modeladmin, request, queryset):
    queryset.update(is_active=False)


@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    actions = [make_inactive]
```

### Polish the names with `Meta`

By default Django pluralizes `Category` as "Categorys". Fix that in the model:

```python
class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name
```

Changing `Meta` makes Django write a small migration, so run `makemigrations` and `migrate`. It does not touch your data.

### Users, groups and permissions

In the admin, under **Users**, you can create people and decide what they may do:

| Setting | Meaning |
|---|---|
| **Staff status** | Allowed to log in to the admin |
| **Superuser status** | Can do everything, no permission checks |
| **Permissions** | Per model: add, change, delete, view |
| **Groups** | A bundle of permissions you assign to many users |

```mermaid
flowchart TD
    U["Someone logs in to the admin"] --> S{"Staff status?"}
    S -->|No| X["Login refused"]
    S -->|Yes| SU{"Superuser?"}
    SU -->|Yes| ALL["Can do everything"]
    SU -->|No| P{"Has the permission for this model and action?"}
    P -->|Yes| OK["Allowed"]
    P -->|No| NO["Model hidden or action blocked"]
```

Example: create an "Editors" group with *add* and *change* on Tool but not *delete*, then put staff users in it.

### Safety notes

- Use a strong password, even in development. Bad habits stick.
- The admin is powerful. Only give **staff** status to people who need it.
- In production, serve the site over HTTPS, and consider moving the admin from `/admin/` to a less obvious path.

### Admin cheat sheet

| I want... | Code |
|---|---|
| Admin login account | `python manage.py createsuperuser` |
| Show a model in the admin | `@admin.register(Model)` |
| Choose list columns | `list_display = [...]` |
| Filter sidebar | `list_filter = [...]` |
| Search box | `search_fields = [...]` |
| Edit in the list | `list_editable = [...]` |
| ManyToMany picker | `filter_horizontal = [...]` |
| Edit related rows inline | `inlines = [MyInline]` |
| Bulk action | `actions = [my_action]` |
| Fix plural name | `Meta: verbose_name_plural` |

### Practice

1. Create a superuser and log in.
2. Register `Category`, `Tool` and `Tag` using `ModelAdmin` classes.
3. For `Tool`, show name, category, rating and active status. Add a filter for category and active, plus a search box.
4. Make `rating` and `is_active` editable straight from the list.
5. Add the `ToolInline` to the Category page and create a new tool from there.
6. Add the `make_inactive` action and use it on two tools.
7. Add a tool-count column to the Category list.
8. Create a second user who is staff but has only *view* and *change* permission on Tool. Log in as them and see what they cannot do.

---

## Lesson 8: APIs explained, every type

This lesson explains **what an API is**, **how the web talks (HTTP)**, and **every major kind of API** (REST, SOAP, GraphQL, gRPC, WebSocket, Server-Sent Events, webhooks, RPC and more), so you can pick the right one. Then we make our first tiny API in Django.

> The diagrams are written in **Mermaid**, which GitHub draws automatically. In a plain editor you may see the diagram code instead.

### The restaurant, once more

| Style | In the restaurant | Meaning |
|---|---|---|
| **REST** | Ordering from a fixed menu, one dish per request | Standard, simple, everywhere |
| **GraphQL** | A custom order: "only these ingredients, nothing else" | The client picks exactly the fields it wants |
| **gRPC** | Kitchens talking over a fast intercom in shorthand code | Quick, compact, service to service |
| **SOAP** | A formal printed order form with strict boxes to fill | Strict, XML, enterprise |
| **WebSocket** | A phone call that stays open: both sides can talk any time | Real-time, two-way |
| **Server-Sent Events** | A radio broadcast: you listen, you cannot talk back | Real-time, server to client only |
| **Webhook** | The restaurant calls *you* when your table is ready | The server notifies you of an event |

---

### Part 1: What is an API?

**API** stands for **Application Programming Interface**.

- **Application:** any software.
- **Programming:** it is used by other programs, not by people clicking.
- **Interface:** the "front desk" you talk to. You do not see the kitchen, only the menu and the rules for ordering.

An API is a **contract**. It says: "If you send me a request in *this* format, I will do *this* and send back a response in *that* format." You never need to know how the kitchen works inside.

**An API is not a protocol.** A protocol (like HTTP) is the set of rules for sending messages. An API is the set of things a piece of software offers, *using* a protocol.

#### APIs exist at many levels

| Kind | Example |
|---|---|
| **Library / language API** | The functions of Python's `json` module |
| **Operating system API** | Asking the OS to open a file or draw a window |
| **Hardware API** | Reading a phone's camera or GPS |
| **Web API** | A server you call over the internet (the ones in this lesson) |

When people say "API" in backend work, they almost always mean a **web API**.

#### Why do we need web APIs?

- A website, a mobile app and a smart watch can all use the **same backend**.
- The frontend (React, Next.js) is **separate** from the backend (Django), so each team can work on its own.
- Other companies can build on your service (payments, maps, weather, AI).
- The backend stays the **gatekeeper**: it checks who you are, validates data and applies the rules.

```mermaid
flowchart LR
    W["Website<br/>React / Next.js"] --> API["Backend API<br/>Django"]
    M["Mobile app"] --> API
    P["Partner service"] --> API
    API --> L["Business logic<br/>checks and rules"]
    L --> DB[("Database")]
    L --> X["Other services<br/>payments, email, AI"]
```

The frontend **never talks to the database directly**. It can only do what the API allows.

---

### Part 2: How the web talks (HTTP basics)

Almost every web API sits on top of **HTTP** (HyperText Transfer Protocol): the rules for the messages a **client** (browser, app, another server) and a **server** send each other. **HTTPS** is HTTP with encryption, so nobody in the middle can read or change the messages. Always use HTTPS in production.

HTTP is **request then response**: the client asks, the server answers, and the conversation ends.

```mermaid
sequenceDiagram
    participant C as Client (React app)
    participant S as Server (Django API)
    C->>S: Request: GET /api/tools/1/
    S-->>C: Response: 200 OK with JSON body
```

#### Anatomy of a URL

```text
  https://api.example.com:443/api/v1/tools/?is_active=true&page=2
  └─┬──┘   └──────┬──────┘└┬─┘└────┬─────┘ └───────┬────────────┘
  scheme        host     port    path          query string
 (protocol)  (the server)      (which resource)  (extra options)
```

#### Anatomy of a request and a response

A **request** has four parts:

```text
POST /api/tools/ HTTP/1.1                      ← method + path
Host: api.example.com                          ┐
Content-Type: application/json                 │ headers
Authorization: Bearer eyJhbGciOi...            ┘
                                               ← blank line
{"name": "Gemini", "rating": 4}                ← body (optional)
```

A **response** has three parts:

```text
HTTP/1.1 201 Created                           ← status code
Content-Type: application/json                 ← headers
Location: /api/tools/5/
                                               ← blank line
{"id": 5, "name": "Gemini", "rating": 4}       ← body
```

#### HTTP methods

| Method | Meaning | Safe? | Idempotent? |
|---|---|---|---|
| **GET** | Read a resource | Yes | Yes |
| **POST** | Create a resource, or trigger an action | No | No |
| **PUT** | **Replace** a resource completely | No | Yes |
| **PATCH** | **Partially** update a resource | No | Usually not guaranteed |
| **DELETE** | Remove a resource | No | Yes |
| **HEAD** | Like GET but returns headers only | Yes | Yes |
| **OPTIONS** | Ask what is allowed (also used by CORS) | Yes | Yes |

- **Safe** means it does not change data.
- **Idempotent** means doing it many times has the same effect as doing it once. Deleting item 5 twice leaves the same result as deleting it once. Sending POST twice creates **two** items.

PUT and PATCH both update one item. The difference is how much you send:

```text
PUT   /api/tools/1/   {"name": "Claude", "description": "...", "rating": 4, "is_active": true, "category": 1}
PATCH /api/tools/1/   {"rating": 4}
```

#### Status codes

The server tells the client what happened with a three-digit code:

| Range | Meaning | Common ones |
|---|---|---|
| **1xx** | Informational | `101 Switching Protocols` (used when WebSockets start) |
| **2xx** | Success | `200 OK`, `201 Created`, `202 Accepted`, `204 No Content` |
| **3xx** | Redirect | `301 Moved Permanently`, `302 Found`, `304 Not Modified` |
| **4xx** | The client made a mistake | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `405 Method Not Allowed`, `409 Conflict`, `415 Unsupported Media Type`, `422 Unprocessable Content`, `429 Too Many Requests` |
| **5xx** | The server made a mistake | `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable`, `504 Gateway Timeout` |

Remember: **401** means "I do not know who you are" (not logged in). **403** means "I know who you are, but you are not allowed".

#### Useful headers

| Header | Direction | Purpose |
|---|---|---|
| `Content-Type` | both | The format of the body, such as `application/json` |
| `Accept` | request | The format the client wants back |
| `Authorization` | request | Credentials, such as `Bearer <token>` |
| `Origin` | request | Where a browser request came from (used by CORS) |
| `Cache-Control`, `ETag` | response | Caching rules |
| `Location` | response | Where a new resource lives (after `201`) |
| `Set-Cookie` / `Cookie` | response / request | Cookies and sessions |
| `Retry-After` | response | How long to wait after a `429` or `503` |

#### JSON

Most web APIs send data as **JSON** (JavaScript Object Notation): text made of objects `{}`, lists `[]`, strings, numbers, `true`, `false` and `null`.

```json
{
  "id": 1,
  "name": "Claude",
  "rating": 5,
  "is_active": true,
  "category": {"id": 1, "name": "Chat"},
  "tags": ["fast", "free"]
}
```

#### Try it from the terminal

`curl` sends requests from the command line:

```bash
curl -i http://127.0.0.1:8000/api/tools/              # GET, show headers too (-i)

curl -X POST http://127.0.0.1:8000/api/tools/ \
     -H "Content-Type: application/json" \
     -d '{"name": "Gemini", "rating": 4}'
```

Other tools: **Postman**, **Insomnia**, **Bruno**, **HTTPie**, and the **Network tab** in your browser's developer tools.

---

### Part 3: The families of APIs

There are two useful ways to sort APIs.

#### A. By who is allowed to use them

| Kind | Who uses it | Example |
|---|---|---|
| **Open / public API** | Anyone (often with a free key) | A weather or maps API |
| **Partner API** | Specific business partners, under a contract | A shipping company's API for its clients |
| **Private / internal API** | Only your own apps and teams | The API behind your own React app |
| **Composite API** | Combines several calls into one | One call that fetches a user, their orders and their invoices together |

#### B. By style and communication pattern

```mermaid
flowchart TD
    A["Web APIs"] --> R["Request and response<br/>client always asks first"]
    A --> S["Streaming and real time<br/>a connection stays open"]
    A --> E["Event callbacks<br/>server tells you when something happens"]

    R --> R1["REST"]
    R --> R2["SOAP"]
    R --> R3["GraphQL"]
    R --> R4["gRPC (unary)"]
    R --> R5["JSON-RPC / XML-RPC"]

    S --> S1["WebSocket (two-way)"]
    S --> S2["Server-Sent Events (server to client)"]
    S --> S3["gRPC streaming"]

    E --> E1["Webhooks"]
    E --> E2["Message queues and brokers"]
```

Now each one in detail.

---

### Part 4: Every API type in detail

#### 1. REST

**REST** = **RE**presentational **S**tate **T**ransfer. It is an **architectural style**, a set of design rules (from Roy Fielding's 2000 thesis), not a protocol and not a product. An API that follows the rules is **RESTful**. It almost always runs over HTTP and sends JSON.

**The idea:** everything is a **resource** (a tool, a category, a user) with its own URL. You use the standard HTTP methods to work with it.

| Action | Request | Typical response |
|---|---|---|
| List tools | `GET /api/tools/` | `200` + list |
| One tool | `GET /api/tools/1/` | `200` + object, or `404` |
| Create | `POST /api/tools/` | `201` + new object |
| Replace | `PUT /api/tools/1/` | `200` + object |
| Partial update | `PATCH /api/tools/1/` | `200` + object |
| Delete | `DELETE /api/tools/1/` | `204` (no body) |
| Related items | `GET /api/categories/1/tools/` | `200` + list |

**The REST rules (constraints):**

1. **Client-server:** the frontend and backend are separate.
2. **Stateless:** every request carries everything the server needs (like the login token). The server remembers nothing between requests. This makes it easy to run many servers.
3. **Cacheable:** responses say whether they can be reused.
4. **Uniform interface:** the same few methods on every resource, with predictable URLs.
5. **Layered system:** proxies, load balancers and gateways can sit in between.
6. **Code on demand** (optional): the server can send code to run, which is rarely used.

**URL design habits:**

- Use **nouns, plural**: `/api/tools/`, not `/getTools` or `/createTool`.
- The **method** is the verb.
- Nest only one level: `/api/categories/1/tools/`.
- Use **query parameters** for options: `?is_active=true&ordering=-rating`.

**How "RESTful" is your API?** The Richardson Maturity Model has four levels:

```mermaid
flowchart LR
    L0["Level 0<br/>One URL, one method<br/>for everything"] --> L1["Level 1<br/>Separate resources<br/>with their own URLs"]
    L1 --> L2["Level 2<br/>Proper HTTP methods<br/>and status codes"]
    L2 --> L3["Level 3<br/>Hypermedia links<br/>(HATEOAS)"]
```

Most real-world "REST APIs" are **Level 2**, and that is perfectly fine. **HATEOAS** means each response includes links to what you can do next:

```json
{"id": 1, "name": "Claude", "links": {"self": "/api/tools/1/", "category": "/api/categories/1/"}}
```

**Strengths:** simple, works with any language, cacheable, easy to test, huge ecosystem.
**Weaknesses:** you can get **too much** data (over-fetching) or need **several** calls for one screen (under-fetching).
**In Django:** Django REST Framework (DRF), Django Ninja.

#### 2. SOAP

**SOAP** = **S**imple **O**bject **A**ccess **P**rotocol. An older, strict, **XML-based** protocol. Every message is wrapped in an **envelope**, and the service is described by a **WSDL** file (a machine-readable contract listing every operation and data type).

```xml
<soap:Envelope xmlns:soap="http://www.w3.org/2003/05/soap-envelope">
  <soap:Header/>
  <soap:Body>
    <GetTool>
      <Id>1</Id>
    </GetTool>
  </soap:Body>
</soap:Envelope>
```

```text
┌─────────────── Envelope ───────────────┐
│ ┌──────────── Header ───────────────┐  │  optional: security, transactions
│ └───────────────────────────────────┘  │
│ ┌──────────── Body ─────────────────┐  │  the actual request or response
│ └───────────────────────────────────┘  │
└────────────────────────────────────────┘
```

- Usually sent over HTTP with `POST` to **one** URL, but can use other transports (like email).
- Built-in standards for security (WS-Security), reliability and transactions.
- **Strengths:** strict contracts, strong tooling in enterprise languages, formal error handling.
- **Weaknesses:** verbose, heavy XML, harder to read and debug, slower to build against.
- **Where you meet it:** banks, insurance, government, telecom, older enterprise systems.
- **In Django:** you would mostly **call** SOAP services (for example with the `zeep` library) rather than build them.

#### 3. GraphQL

A **query language** for APIs, created at Facebook and open-sourced in 2015. There is usually **one** endpoint (like `POST /graphql`). The client sends a query describing **exactly the fields it wants**, and the server returns exactly that.

```graphql
query {
  tool(id: 1) {
    name
    rating
    category { name }
  }
}
```

Response:

```json
{"data": {"tool": {"name": "Claude", "rating": 5, "category": {"name": "Chat"}}}}
```

```mermaid
flowchart LR
    subgraph REST
        R1["GET /tools/1/"] --> R2["Whole tool object<br/>even unused fields"]
        R3["GET /categories/1/"] --> R4["Second call for the category"]
    end
    subgraph GraphQL
        G1["One query:<br/>tool name, rating,<br/>category name"] --> G2["Exactly those fields,<br/>one round trip"]
    end
```

- **Three operation types:** **Query** (read), **Mutation** (change data), **Subscription** (live updates, usually over WebSocket).
- Has a **schema**: a typed description of everything you can ask for. It is self-documenting.
- **Strengths:** no over- or under-fetching, one request per screen, great for many different clients (web, mobile, watch).
- **Weaknesses:** caching is harder (almost everything is a POST to one URL), a client can send a very expensive query, and the server can easily suffer the N+1 problem (see Lesson 6).
- **In Django:** Strawberry, Graphene-Django.

#### 4. gRPC

**gRPC** is a high-performance **remote procedure call** framework created at Google. You call a function on another server as if it were local.

- Runs on **HTTP/2**.
- Messages use **Protocol Buffers** (protobuf), a compact **binary** format, instead of text JSON.
- You define the contract in a `.proto` file, and tools **generate client and server code** for many languages.

```protobuf
service ToolService {
  rpc GetTool (ToolRequest) returns (Tool);
}

message ToolRequest { int32 id = 1; }
message Tool { int32 id = 1; string name = 2; int32 rating = 3; }
```

```mermaid
flowchart LR
    C["Client code<br/>calls tool_service.GetTool"] --> STUB["Generated client stub"]
    STUB -->|"HTTP/2 + protobuf (binary)"| SRV["Generated server code"]
    SRV --> IMPL["Your server function"]
```

It supports four call styles: **unary** (one request, one response), **server streaming**, **client streaming** and **bidirectional streaming**.

- **Strengths:** very fast, small messages, strongly typed, built-in streaming, great for **microservices** talking to each other.
- **Weaknesses:** not human-readable, browsers cannot call it directly (they need a gRPC-Web proxy), steeper learning curve.
- **In Python:** the `grpcio` packages.

#### 5. WebSocket

A **persistent, two-way** connection between client and server. It **starts as a normal HTTP request** asking to upgrade, the server answers `101 Switching Protocols`, and from then on the connection stays open. **Either side can send a message at any time.**

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: HTTP request: please upgrade to WebSocket
    S-->>C: 101 Switching Protocols
    Note over C,S: Connection stays open
    C->>S: message: hello
    S-->>C: message: hi
    S-->>C: message: new notification (no request needed)
    C->>S: message: typing
    S-->>C: message: someone else is typing
```

```javascript
const ws = new WebSocket("wss://example.com/ws/chat/");
ws.onmessage = (event) => console.log(event.data);
ws.onopen = () => ws.send("hello");
```

- URLs start with `ws://` or, encrypted, `wss://`.
- **Strengths:** instant, low delay, true two-way messaging.
- **Weaknesses:** every open connection uses server resources, so scaling is harder. There are no built-in status codes, methods or caching, so you design your own message format.
- **Where:** chat, live notifications, collaborative editing, multiplayer games, live dashboards.
- **In Django:** needs an **ASGI** server and **Django Channels**. This is exactly why the ASGI stage appeared in the request lifecycle in Section 4.

#### 6. Server-Sent Events (SSE)

A **one-way** stream from the server to the browser, over plain HTTP. The browser opens a request, and the server keeps the response open, sending messages as they happen.

```mermaid
sequenceDiagram
    participant C as Browser
    participant S as Server
    C->>S: GET /api/stream/ (Accept: text/event-stream)
    S-->>C: 200 OK, connection stays open
    S-->>C: data: first update
    S-->>C: data: second update
    S-->>C: data: third update
```

```javascript
const source = new EventSource("/api/stream/");
source.onmessage = (e) => console.log(e.data);
```

The server responds with `Content-Type: text/event-stream` and lines like `data: first update`, followed by a blank line.

- **Strengths:** much simpler than WebSocket, works over normal HTTP, the browser **reconnects automatically**.
- **Weaknesses:** server to client only, text only.
- **Where:** live feeds, progress bars, notifications, and **streaming AI answers word by word**.

#### 7. Webhooks

A webhook is an **"API in reverse"**. Instead of you asking again and again "did anything happen?", the other service **sends an HTTP POST to a URL you provide** when something happens.

```mermaid
sequenceDiagram
    participant U as Customer
    participant P as Payment service
    participant Y as Your Django app
    U->>P: pays for an order
    P->>Y: POST /webhooks/payment/ with event JSON
    Y-->>P: 200 OK (received)
    Y->>Y: mark the order as paid
```

- **Examples:** a payment succeeds (Stripe), someone pushes code (GitHub), a message arrives (WhatsApp).
- **In Django it is just a normal view** that accepts POST:

```python
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

@csrf_exempt            # the sender has no CSRF token
@require_POST
def payment_webhook(request):
    signature = request.headers.get("X-Signature")
    # 1. verify the signature using the shared secret (never trust unverified data)
    # 2. save the event, then reply quickly
    return HttpResponse(status=200)
```

**Webhook good practice:**

- **Verify the signature** (usually an HMAC) so only the real sender is trusted.
- **Reply fast** with a `2xx`, and do slow work later in a background job.
- **Expect retries and duplicates**: the sender retries if you fail, so handle the same event safely twice (idempotency).
- You need a **public HTTPS URL** (use a tunneling tool while developing locally).

#### 8. RPC-style APIs (JSON-RPC and XML-RPC)

**RPC** = **R**emote **P**rocedure **C**all. Instead of resources and URLs, you call a **named function** and pass parameters. REST is about *nouns* (things); RPC is about *verbs* (actions).

```json
{"jsonrpc": "2.0", "method": "get_tool", "params": {"id": 1}, "id": 1}
```

Response:

```json
{"jsonrpc": "2.0", "result": {"id": 1, "name": "Claude"}, "id": 1}
```

- **JSON-RPC** uses JSON, **XML-RPC** uses XML (an ancestor of SOAP). gRPC is a modern, binary RPC.
- **Strengths:** simple, great for "do this action" calls.
- **Weaknesses:** no shared conventions for URLs, caching or errors beyond the spec.
- **Where you meet it today:** the **Model Context Protocol (MCP)**, used to connect AI assistants to tools, is built on JSON-RPC 2.0.

#### 9. Polling and long polling (older tricks for "live" data)

Before WebSocket and SSE, developers faked real time with plain REST:

| Technique | How it works | Problem |
|---|---|---|
| **Short polling** | Ask `GET /api/messages/` every few seconds | Wastes requests; delayed updates |
| **Long polling** | The server holds the request open until there is news, then answers; the client asks again straight away | Heavier on the server, still clumsy |

They still work and are simple, but WebSocket or SSE is better when you truly need real time.

#### 10. Message brokers and event-driven APIs

Services can also talk through a **broker** instead of calling each other directly. A producer puts a message on a queue or topic, and consumers pick it up when ready (so neither side waits for the other).

```mermaid
flowchart LR
    P["Producer<br/>order service"] --> B["Broker<br/>RabbitMQ, Kafka, Redis"]
    B --> C1["Consumer<br/>email service"]
    B --> C2["Consumer<br/>billing service"]
```

- **AMQP** (RabbitMQ), **Kafka** and **MQTT** (tiny messages for IoT devices) are common protocols and platforms.
- In Django, **Celery** (background jobs) is the most common way you will meet this idea.

#### 11. Others you may hear about

- **tRPC:** call backend functions from a TypeScript frontend with shared types and no schema files. It is for full-TypeScript stacks, so not for Django.
- **OData:** a standard way of querying data over REST, common in Microsoft tools.
- **Hypermedia APIs** and **JSON:API:** conventions for how REST responses should be shaped.

---

### Part 5: Choosing the right one

#### Comparison table

| Style | Transport | Data format | Direction | Best for | Watch out for | Django tool |
|---|---|---|---|---|---|---|
| **REST** | HTTP | JSON (any) | Client asks, server answers | Most web and mobile apps | Over- and under-fetching | DRF, Django Ninja |
| **SOAP** | HTTP (others possible) | XML | Client asks, server answers | Banks, enterprise, legacy | Verbose and heavy | `zeep` (client) |
| **GraphQL** | HTTP, one endpoint | JSON | Client asks, server answers (+ subscriptions) | Complex UIs, many clients | Caching, expensive queries | Strawberry, Graphene-Django |
| **gRPC** | HTTP/2 | Protobuf (binary) | Calls and streaming | Microservices | Browsers need a proxy | `grpcio` |
| **WebSocket** | WS (upgrades from HTTP) | Any text or binary | **Two-way** | Chat, live apps, games | Scaling connections | Django Channels (ASGI) |
| **SSE** | HTTP | Text events | **Server to client** | Live feeds, AI streaming | One-way only | Streaming responses (ASGI) |
| **Webhook** | HTTP POST | Usually JSON | Their server to yours | Event notifications | Security, retries | A plain Django view |
| **JSON-RPC** | HTTP or others | JSON | Client asks, server answers | Action-style calls, tool protocols | No shared conventions | Custom views |

#### Which one should I pick?

```mermaid
flowchart TD
    S["What do you need?"] --> Q1{"Does the server need to<br/>push data in real time?"}
    Q1 -->|Yes| Q2{"Must the client send<br/>messages back instantly too?"}
    Q2 -->|Yes| WS["WebSocket"]
    Q2 -->|No| SSE["Server-Sent Events"]
    Q1 -->|No| Q3{"Another service should tell<br/>you when an event happens?"}
    Q3 -->|Yes| WH["Webhook"]
    Q3 -->|No| Q4{"Fast internal calls between<br/>your own services?"}
    Q4 -->|Yes| GRPC["gRPC"]
    Q4 -->|No| Q5{"Many different clients that each<br/>need different fields?"}
    Q5 -->|Yes| GQL["GraphQL"]
    Q5 -->|No| Q6{"Must connect to a<br/>legacy enterprise system?"}
    Q6 -->|Yes| SOAP["SOAP"]
    Q6 -->|No| REST["REST (the safe default)"]
```

**For most projects, including your React or Next.js app talking to Django, start with REST.** Add WebSockets or SSE only for live features, and webhooks when other services need to notify you.

---

### Part 6: Concepts every API needs

#### Authentication vs authorization

| | Question | Failure code |
|---|---|---|
| **Authentication** | *Who are you?* | `401 Unauthorized` |
| **Authorization** | *Are you allowed to do this?* | `403 Forbidden` |

#### Ways to authenticate

| Method | How it works | Good for |
|---|---|---|
| **API key** | A secret string sent in a header (`X-API-Key`) that identifies the calling app | Server-to-server and public APIs |
| **HTTP Basic** | Username and password in a header, on every request | Quick internal tools (always over HTTPS) |
| **Session + cookie** | Login once, the server remembers you, the browser sends a cookie | Django's own pages and admin |
| **Token** | Login once, receive a random token, send `Authorization: Bearer <token>` | Mobile and single-page apps |
| **JWT** | A signed token that carries the user's info; the server verifies the signature without a lookup | Stateless APIs |
| **OAuth 2.0** | A way to let an app act for a user **without** sharing the password ("Log in with Google") | Third-party access |
| **OpenID Connect** | An identity layer on top of OAuth 2.0 that tells you *who* the user is | Single sign-on |

**A JWT** has three parts separated by dots:

```text
  xxxxx.yyyyy.zzzzz
  header . payload . signature
```

The payload is **only encoded, not encrypted**, so anyone can read it. The **signature** proves it was not changed. Never put secrets in it. Give access tokens a short life and use a longer-lived **refresh token** to get new ones.

**How OAuth 2.0 works** (the "authorization code" flow):

```mermaid
sequenceDiagram
    participant U as User
    participant A as Your app
    participant G as Login provider (Google)
    participant R as Provider API
    U->>A: Click "Log in with Google"
    A->>G: Redirect user to the login page
    U->>G: Logs in and approves access
    G-->>A: Redirect back with a one-time code
    A->>G: Exchange the code for an access token
    G-->>A: Access token
    A->>R: Call the API with the token
    R-->>A: The user's data
```

Your app never sees the user's Google password.

#### CORS (Cross-Origin Resource Sharing)

Browsers block a web page from calling an API on a **different origin** (different domain or port) unless the API says it is allowed. Your React app on `localhost:3000` calling Django on `localhost:8000` is a cross-origin call.

```mermaid
sequenceDiagram
    participant B as Browser (React app on :3000)
    participant S as Django API on :8000
    B->>S: OPTIONS /api/tools/ (preflight: may I?)
    S-->>B: Access-Control-Allow-Origin: http://localhost:3000
    B->>S: GET /api/tools/ (the real request)
    S-->>B: 200 OK with data
```

- **CORS is enforced by the browser**, not by the server. `curl` and server-to-server calls ignore it.
- In Django you configure it with the `django-cors-headers` package, and you list the allowed origins. Do **not** allow everything (`*`) on a private API.

#### Rate limiting (throttling)

The API limits how many requests a client can make (for example 100 per minute) to stop abuse. When you exceed it, you get **`429 Too Many Requests`**, often with a `Retry-After` header.

#### Versioning

APIs change, but old apps keep using the old shape. **Version** your API so you can improve it without breaking people:

| Method | Example |
|---|---|
| **In the URL** (most common) | `/api/v1/tools/` |
| In a header | `Accept: application/vnd.myapp.v1+json` |
| In the query string | `/api/tools/?version=1` |

#### Pagination, filtering, sorting and search

Never return a million rows at once.

| Need | Example |
|---|---|
| **Page number** | `/api/tools/?page=2` |
| **Limit and offset** | `/api/tools/?limit=10&offset=20` |
| **Cursor** (best for big, changing data) | `/api/tools/?cursor=abc123` |
| **Filter** | `/api/tools/?is_active=true&category=1` |
| **Sort** | `/api/tools/?ordering=-rating` |
| **Search** | `/api/tools/?search=cla` |

A paginated response usually looks like this:

```json
{"count": 42, "next": "/api/tools/?page=3", "previous": "/api/tools/?page=1", "results": [ ... ]}
```

#### Errors

Return the **right status code** and a **consistent body**, so the frontend can show helpful messages:

```json
{"detail": "Not found."}
```

```json
{"name": ["This field is required."], "rating": ["Ensure this value is less than or equal to 5."]}
```

#### Idempotency keys

Because POST is not idempotent, a network retry can create duplicates (two payments!). Some APIs let the client send a unique `Idempotency-Key` header so the server can recognize a repeat and return the first result.

#### Caching

Responses can include `Cache-Control` and an `ETag` (a fingerprint). If nothing changed, the server replies `304 Not Modified` with no body, saving time and bandwidth. Caching works most easily with GET.

#### Documentation: OpenAPI and Swagger

**OpenAPI** is a standard file format that describes every endpoint, the data it takes and returns, and the errors. **Swagger UI** and **Redoc** turn that file into a clickable page where people can read and try the API. In Django, `drf-spectacular` generates it for you. An API with no documentation is hard to use.

#### API security checklist

- Always use **HTTPS**.
- **Validate** every input. Never trust the client.
- Check **authorization** on every endpoint, not only login.
- Keep secrets (keys, passwords) out of URLs, code and git.
- Rate-limit, and log suspicious activity.
- Return only the data the user is allowed to see.
- Keep Django and your packages updated.

---

### Part 7: Your first API in Django (no framework)

An API is just a view that returns **JSON** instead of HTML. Django has `JsonResponse` for that.

```python
# <your-app>/views.py
from django.http import JsonResponse
from .models import Tool

def tools_api(request):
    tools = list(Tool.objects.values("id", "name", "rating", "category__name"))
    return JsonResponse(tools, safe=False)      # safe=False is needed to send a list


def tool_api_detail(request, tool_id):
    try:
        tool = Tool.objects.values("id", "name", "rating", "category__name").get(id=tool_id)
    except Tool.DoesNotExist:
        return JsonResponse({"detail": "Not found."}, status=404)
    return JsonResponse(tool)
```

```python
# <your-app>/urls.py
urlpatterns = [
    path("api/tools/", views.tools_api),
    path("api/tools/<int:tool_id>/", views.tool_api_detail),
]
```

Open `http://127.0.0.1:8000/<your-path>/api/tools/` in the browser, or run `curl -i` against it. You will see JSON and a `Content-Type: application/json` header.

**What we did, in API words:** we converted Python objects from the database into JSON. That conversion is called **serialization**. Reading JSON from a request and turning it into validated Python data is **deserialization**.

```mermaid
flowchart LR
    DB[("Database")] --> M["Python model objects"]
    M -->|"serialize"| J["JSON text"]
    J --> F["Frontend"]
    F -->|"JSON request body"| D["Deserialize + validate"]
    D --> M2["Python data"]
    M2 --> DB
```

**Why not keep doing it by hand?** Writing every field, every validation, every error, every method, pagination, login and permissions yourself gets long and error-prone. **Django REST Framework** gives you all of these ready made:

- **Serializers:** convert and validate data.
- **Views, viewsets and routers:** CRUD endpoints in a few lines.
- **Authentication and permissions:** sessions, tokens, custom rules.
- **Pagination, filtering, throttling.**
- **Proper JSON errors** and content negotiation.
- A **browsable API** page for testing in the browser.

That is Lesson 9.

---

### API cheat sheet

| I want... | Use |
|---|---|
| Standard CRUD for a web or mobile app | **REST** |
| The client to choose exact fields | **GraphQL** |
| Fast calls between my own microservices | **gRPC** |
| Instant two-way messages | **WebSocket** |
| Live updates, server to browser only | **SSE** |
| To be told when something happens elsewhere | **Webhook** |
| To integrate with a legacy enterprise system | **SOAP** |
| Action-style remote calls | **JSON-RPC** |

| Status | Remember it as |
|---|---|
| `200` | OK |
| `201` | Created |
| `204` | Done, nothing to return |
| `400` | Your data is wrong |
| `401` | Who are you? |
| `403` | You are not allowed |
| `404` | Not found |
| `429` | Slow down |
| `500` | Server bug |

### Practice

1. In your own words, explain the difference between an API, HTTP and REST.
2. For each, say which API type you would choose and why: (a) a to-do app with a React frontend, (b) a live chat room, (c) a payment confirmation from Stripe, (d) two internal services exchanging thousands of messages per second, (e) a bank connecting to a 20-year-old partner system, (f) showing an AI answer as it is generated.
3. Write the REST requests (method + URL + status code) to list, create, partially update and delete a `Category`.
4. Use `curl -i` to call any public JSON API and identify the status code, two headers and the body.
5. Build the `JsonResponse` endpoints above for your `Tool` model and test them with `curl` and in the browser.
6. Add a `?is_active=true` filter to your list endpoint by reading `request.GET`.
7. Return a proper JSON `404` for a missing tool, as shown above.
8. Draw a Mermaid sequence diagram of a login flow that returns a token and then uses it to call a protected endpoint.

---

## Lesson 9: Building REST APIs with Django REST Framework

In Lesson 8 you hand-wrote `JsonResponse` views. That works, but you would have to write validation, error handling, methods, pagination and permissions yourself. **Django REST Framework (DRF)** gives you all of these ready-made.

> **Version note:** DRF releases follow Django's releases. At the time of writing, the DRF 3.16 announcement lists support for Django 5.1 and the 5.2 LTS, with a minimum of Django 4.2. If you use a newer Django, check DRF's release notes for the supported versions.

### Install and register

```bash
pipenv install djangorestframework
```

(pip: `pip install djangorestframework`. uv: `uv add djangorestframework`. See [Package managers](#5-package-managers).)

In `settings.py`:

```python
INSTALLED_APPS = [
    # ...
    "rest_framework",
    "playground",
]
```

### How a DRF request flows

```mermaid
sequenceDiagram
    participant C as Client (React app)
    participant R as Router and URLs
    participant V as ViewSet
    participant S as Serializer
    participant DB as Database
    Note over C,DB: GET /api/tools/ (list)
    C->>R: GET /api/tools/
    R->>V: call the list action
    V->>DB: query the Tool table
    DB-->>V: Tool objects
    V->>S: serialize the objects
    S-->>V: Python dicts
    V-->>C: 200 OK, JSON list
    Note over C,DB: POST /api/tools/ (create)
    C->>R: POST /api/tools/ with JSON body
    R->>V: call the create action
    V->>S: validate the JSON
    S-->>V: valid data (or errors)
    V->>DB: INSERT the new row
    V-->>C: 201 Created, JSON object
```

The new piece is the **serializer**. It sits between your models and JSON and does three jobs:

```mermaid
flowchart LR
    M["Model object<br/>Tool"] -->|"1. Serialize"| D["Python dict"]
    D --> J["JSON<br/>sent to the client"]
    J2["JSON<br/>from the client"] -->|"2. Deserialize"| D2["Python dict"]
    D2 -->|"3. Validate"| OK{"Valid?"}
    OK -->|Yes| SAVE["save() creates or updates the model"]
    OK -->|No| ERR["400 Bad Request with errors"]
```

---

### Serializers

Create `<your-app>/serializers.py`:

```python
from rest_framework import serializers
from .models import Category, Tool, Tag


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name"]


class ToolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tool
        fields = ["id", "name", "description", "rating", "is_active",
                  "category", "tags", "created_at"]
        read_only_fields = ["created_at"]

    def validate_rating(self, value):
        if not 0 <= value <= 5:
            raise serializers.ValidationError("Rating must be between 0 and 5.")
        return value
```

- `ModelSerializer` builds the fields from your model automatically.
- List `fields` **explicitly**. `fields = "__all__"` can leak columns you add later.
- By default a ForeignKey shows as the **id** (`"category": 1`) and a ManyToMany as a list of ids (`"tags": [1, 2]`).
- `validate_<field>(self, value)` runs a custom check on one field. A `validate(self, data)` method checks across several fields.
- `read_only_fields` are sent out but ignored on input.

**How validation runs:**

```mermaid
flowchart TD
    A["serializer.is_valid()"] --> B{"Field types and<br/>required fields OK?"}
    B -->|No| E["errors dictionary"]
    B -->|Yes| C{"validate_field methods pass?"}
    C -->|No| E
    C -->|Yes| D{"validate method<br/>(whole object) passes?"}
    D -->|No| E
    D -->|Yes| OK["valid: serializer.validated_data"]
    OK --> S["serializer.save()"]
    E --> R["400 Bad Request"]
```

#### Try it in the shell

```python
from playground.models import Tool
from playground.serializers import ToolSerializer

tool = Tool.objects.first()
ToolSerializer(tool).data                            # one object to a dict
ToolSerializer(Tool.objects.all(), many=True).data   # many objects to a list

s = ToolSerializer(data={"name": "Gemini", "rating": 9})
s.is_valid()        # False
s.errors            # {'rating': ['Rating must be between 0 and 5.']}

s = ToolSerializer(data={"name": "Gemini", "rating": 4})
s.is_valid()        # True
s.save()            # creates the row
```

#### Showing the category's name instead of an id

Use a **nested** serializer for output, and a separate field for input:

```python
class ToolSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True,
        required=False,
        allow_null=True,
    )

    class Meta:
        model = Tool
        fields = ["id", "name", "description", "rating", "is_active",
                  "category", "category_id", "tags", "created_at"]
        read_only_fields = ["created_at"]
```

```mermaid
flowchart LR
    IN["Request body<br/>category_id: 1"] --> SER["ToolSerializer"]
    SER --> DB[("Tool row<br/>category = Chat")]
    DB --> SER2["ToolSerializer"]
    SER2 --> OUT["Response body<br/>category: id 1, name Chat"]
```

Reads give `"category": {"id": 1, "name": "Chat"}`, and writes send `"category_id": 1`.

---

### Views, from most code to least

#### Level 1: `@api_view` functions (the manual version)

```python
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Tool
from .serializers import ToolSerializer


@api_view(["GET", "POST"])
def tool_list(request):
    if request.method == "GET":
        tools = Tool.objects.select_related("category").prefetch_related("tags")
        return Response(ToolSerializer(tools, many=True).data)

    serializer = ToolSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)      # sends a 400 with errors if invalid
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def tool_detail(request, pk):
    tool = get_object_or_404(Tool, pk=pk)          # DRF turns this into a JSON 404

    if request.method == "GET":
        return Response(ToolSerializer(tool).data)

    if request.method in ("PUT", "PATCH"):
        serializer = ToolSerializer(tool, data=request.data, partial=(request.method == "PATCH"))
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    tool.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
```

- `request.data` is the parsed JSON body.
- `Response` is rendered as JSON for apps, or as a browsable HTML page in a browser.
- PUT vs PATCH from Lesson 8 shows up as `partial=True`, which means "only validate the fields that were sent".

#### Level 2: generic views

DRF has ready-made views for the common patterns:

```python
from rest_framework import generics

class ToolList(generics.ListCreateAPIView):
    queryset = Tool.objects.select_related("category").prefetch_related("tags")
    serializer_class = ToolSerializer

class ToolDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tool.objects.all()
    serializer_class = ToolSerializer
```

```python
path("tools/", views.ToolList.as_view()),
path("tools/<int:pk>/", views.ToolDetail.as_view()),
```

#### Level 3: ViewSets and routers

A **ViewSet** bundles all the actions for one resource. A **router** generates the URLs.

`views.py`:

```python
from django.db.models import Count
from rest_framework import viewsets
from .models import Category, Tool, Tag
from .serializers import CategorySerializer, ToolSerializer, TagSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.annotate(tool_count=Count("tools"))
    serializer_class = CategorySerializer


class ToolViewSet(viewsets.ModelViewSet):
    queryset = Tool.objects.select_related("category").prefetch_related("tags")
    serializer_class = ToolSerializer


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
```

To show the annotated count (from Lesson 6), add a field to `CategorySerializer`:

```python
class CategorySerializer(serializers.ModelSerializer):
    tool_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ["id", "name", "tool_count"]
```

The app's `urls.py`:

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("categories", views.CategoryViewSet)
router.register("tools", views.ToolViewSet)
router.register("tags", views.TagViewSet)

urlpatterns = [
    # ...your existing paths...
    path("api/", include(router.urls)),
]
```

```mermaid
flowchart TD
    REG["router.register('tools', ToolViewSet)"] --> L["/api/tools/"]
    REG --> D["/api/tools/id/"]
    L --> L1["GET: list"]
    L --> L2["POST: create"]
    D --> D1["GET: retrieve"]
    D --> D2["PUT: update"]
    D --> D3["PATCH: partial_update"]
    D --> D4["DELETE: destroy"]
```

The router creates **all of this** for each resource:

| Method | URL | ViewSet action | Status |
|---|---|---|---|
| GET | `/api/tools/` | list | 200 |
| POST | `/api/tools/` | create | 201 |
| GET | `/api/tools/1/` | retrieve | 200 or 404 |
| PUT | `/api/tools/1/` | update | 200 |
| PATCH | `/api/tools/1/` | partial_update | 200 |
| DELETE | `/api/tools/1/` | destroy | 204 |

That is the full REST table from Lesson 8, built from about 15 lines.

**What is inside a `ModelViewSet`?** It is a bundle of small building blocks called **mixins**. Each mixin adds one action, so you can combine only the ones you need:

```mermaid
flowchart TD
    G["GenericViewSet<br/>(queryset, serializer, routing)"] --> MVS["ModelViewSet"]
    LM["ListModelMixin<br/>list"] --> MVS
    CM["CreateModelMixin<br/>create"] --> MVS
    RM["RetrieveModelMixin<br/>retrieve"] --> MVS
    UM["UpdateModelMixin<br/>update and partial_update"] --> MVS
    DM["DestroyModelMixin<br/>destroy"] --> MVS
```

For a read-only API (list and retrieve only), use `ReadOnlyModelViewSet`.

#### The three levels compared

```mermaid
flowchart LR
    A["@api_view functions<br/>most code, full control"] --> B["Generic views<br/>less code"]
    B --> C["ModelViewSet + router<br/>least code"]
```

| Level | Code | Use it when |
|---|---|---|
| `@api_view` functions | Most | You need a custom, unusual endpoint |
| Generic views | Less | You want some control over each URL |
| `ModelViewSet` + router | Least | You need standard CRUD |

---

### The browsable API

Run the server and open `http://127.0.0.1:8000/<your-path>/api/` in the browser. DRF shows a clickable page with every endpoint, and you can send GET, POST and PUT right from the page. A browser asking for HTML gets that page, while a frontend app asking for JSON gets JSON from the same URL.

### Testing with curl

```bash
# list
curl -i http://127.0.0.1:8000/<your-path>/api/tools/

# create
curl -i -X POST http://127.0.0.1:8000/<your-path>/api/tools/ \
     -H "Content-Type: application/json" \
     -d '{"name": "Gemini", "rating": 4, "category_id": 1}'

# partial update
curl -i -X PATCH http://127.0.0.1:8000/<your-path>/api/tools/5/ \
     -H "Content-Type: application/json" \
     -d '{"rating": 5}'

# delete
curl -i -X DELETE http://127.0.0.1:8000/<your-path>/api/tools/5/
```

A bad request returns `400` with useful errors:

```json
{"rating": ["Rating must be between 0 and 5."]}
```

A missing id returns `404` with `{"detail": "No Tool matches the given query."}`. You get both for free.

### Extra routes with `@action`

For something outside plain CRUD, such as `GET /api/categories/1/tools/`:

```python
from rest_framework.decorators import action
from rest_framework.response import Response

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.annotate(tool_count=Count("tools"))
    serializer_class = CategorySerializer

    @action(detail=True, methods=["get"])
    def tools(self, request, pk=None):
        category = self.get_object()
        serializer = ToolSerializer(category.tools.all(), many=True)
        return Response(serializer.data)
```

`detail=True` means it works on one object (`/categories/1/tools/`). `detail=False` means it works on the whole collection.

### An important warning

DRF's **default permission is "allow anyone"**. Right now anybody can create, edit and delete your tools. That is fine on your laptop, but never deploy it like this. As a quick safety net, put this in `settings.py`:

```python
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ],
}
```

Anyone can read, but only logged-in users can write. If you log in through the admin first, the browsable API will work with that session. Proper authentication, tokens and permissions are covered in the next lesson.

### DRF cheat sheet

| I want... | Code |
|---|---|
| Model to JSON | `ModelSerializer` with `Meta.fields` |
| Many objects | `Serializer(qs, many=True)` |
| Validate and save | `is_valid(raise_exception=True)` then `save()` |
| One-field check | `validate_<field>(self, value)` |
| Partial update | `partial=True` |
| Full CRUD in a few lines | `ModelViewSet` + `DefaultRouter` |
| Read-only API | `ReadOnlyModelViewSet` |
| Extra endpoint | `@action(detail=True)` |
| Avoid N+1 | `select_related` / `prefetch_related` in `queryset` |

### Practice

1. Install DRF and register it in `INSTALLED_APPS`.
2. Write serializers for `Category`, `Tag` and `Tool`, including the rating validation.
3. Test them in the shell: serialize, fail validation, then save.
4. Build the `ToolViewSet` and `CategoryViewSet` with a router.
5. Use the browsable API to create, edit and delete a tool.
6. Run every `curl` command above and check the status codes: `201`, `400`, `404`, `204`.
7. Switch the output to show the nested category, and send `category_id` when creating.
8. Check the SQL panel in the debug toolbar: how many queries does the tool list take with and without `select_related`?
9. Add the `tools` action to `CategoryViewSet`.
10. Draw a Mermaid sequence diagram of a `PATCH /api/tools/1/` request through the router, viewset, serializer and database.

---

## Lesson 10: Authentication, permissions, pagination, filtering and docs

Right now your API lets anyone do anything, and returns every row at once. This lesson fixes both, and makes the API ready for a React or Next.js frontend.

> **Version note:** at the time of writing, the drf-spectacular docs list support for Django 3.2 through 6.0 and Django REST Framework 3.12 through 3.17. For `djangorestframework-simplejwt` and `django-filter` I could not confirm support for Django 6.x. If any of them errors on install or startup, check that package's release notes for the supported Django versions.

### The security checkpoints

Every request passes three gates **before** your view code runs:

```mermaid
flowchart LR
    R["Request"] --> A{"1. Authentication<br/>Who are you?"}
    A -->|"No valid credentials"| E1["401 Unauthorized"]
    A -->|"Identified (or anonymous)"| P{"2. Permissions<br/>Are you allowed?"}
    P -->|No| E2["403 Forbidden"]
    P -->|Yes| T{"3. Throttling<br/>Too many requests?"}
    T -->|Yes| E3["429 Too Many Requests"]
    T -->|No| V["Your view runs"]
```

| Gate | Question | Failure |
|---|---|---|
| **Authentication** | Who are you? | `401` |
| **Permissions** | Are you allowed to do this? | `403` |
| **Throttling** | Are you asking too often? | `429` |

---

### Part 1: Authentication

#### Pick a method

| Method | How it works | Good for |
|---|---|---|
| **Session** | A cookie after logging in (admin, browsable API) | Django-rendered pages |
| **Token** | A random key stored in the database: `Authorization: Token <key>` | Simple apps, mobile |
| **JWT** | A signed token: `Authorization: Bearer <access>` | React or Next.js frontends |

For a separate frontend, **JWT with `djangorestframework-simplejwt`** is the most common choice, so this lesson uses it.

```bash
pipenv install djangorestframework-simplejwt
```

`settings.py`:

```python
from datetime import timedelta

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",   # keeps the browsable API login working
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ],
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
}
```

`urls.py` (project or app level):

```python
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # ...
    path("api/token/", TokenObtainPairView.as_view()),
    path("api/token/refresh/", TokenRefreshView.as_view()),
]
```

#### The JWT flow

```mermaid
sequenceDiagram
    participant F as Frontend (React)
    participant API as Django API
    F->>API: POST /api/token/ with username and password
    API-->>F: access token + refresh token
    F->>API: GET /api/tools/ with header Authorization Bearer access
    API-->>F: 200 OK with data
    Note over F,API: 15 minutes later the access token expires
    F->>API: GET /api/tools/ with the old access token
    API-->>F: 401 Unauthorized
    F->>API: POST /api/token/refresh/ with the refresh token
    API-->>F: a new access token
    F->>API: GET /api/tools/ with the new access token
    API-->>F: 200 OK with data
```

A **short-lived access token** limits the damage if it leaks. The **refresh token** keeps users logged in without asking for their password again.

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
     -H "Content-Type: application/json" \
     -d '{"username": "mustafa", "password": "your-password"}'

curl http://127.0.0.1:8000/<your-path>/api/tools/ \
     -H "Authorization: Bearer <paste the access token>"
```

**A JWT has three parts**, separated by dots: `header.payload.signature`. The payload is **only encoded, not encrypted**, so anyone can read it. The signature proves it was not changed. Never put secrets in it.

**Frontend note:** where the frontend stores tokens matters. `localStorage` is easy, but any injected script (XSS) can read it. `httpOnly` cookies are safer. This is covered in the React and Next.js lesson.

#### The alternative: DRF's built-in token authentication

Add `"rest_framework.authtoken"` to `INSTALLED_APPS`, run `migrate`, add `rest_framework.authentication.TokenAuthentication` to the authentication classes, and expose `rest_framework.authtoken.views.obtain_auth_token`. You then send `Authorization: Token <key>`. It is simpler, but the token never expires by default.

#### A registration endpoint

```python
# serializers.py
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def validate_password(self, value):
        validate_password(value)          # Django's built-in strength rules
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)   # hashes the password
```

```python
# views.py
from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class MeView(APIView):                    # "who am I?" for the frontend
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        u = request.user
        return Response({"id": u.id, "username": u.username, "email": u.email})
```

```mermaid
flowchart LR
    A["POST /register/<br/>username, email, password"] --> B["RegisterSerializer<br/>validates the password"]
    B --> C["create_user<br/>hashes the password"]
    C --> D[("User table<br/>stores only the hash")]
    D --> E["201 Created<br/>password never returned"]
```

Never use `User.objects.create(...)` for passwords, because it stores the plain text. `create_user` hashes it.

---

### Part 2: Permissions

#### Built-in classes

| Class | Who gets in |
|---|---|
| `AllowAny` | Everyone |
| `IsAuthenticated` | Logged-in users |
| `IsAuthenticatedOrReadOnly` | Everyone can read, only logged-in users can write |
| `IsAdminUser` | Staff users only |
| `DjangoModelPermissions` | Uses the add, change and delete permissions from the admin (Lesson 7) |

Set a default in `settings.py` (as above) and override it per view:

```python
class ToolViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
```

#### Different rules per action

```python
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser

class ToolViewSet(viewsets.ModelViewSet):
    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [AllowAny()]
        if self.action == "destroy":
            return [IsAdminUser()]
        return [IsAuthenticated()]
```

#### A custom permission: "only the owner can edit"

First add an owner to your model (then run `makemigrations` and `migrate`):

```python
from django.conf import settings

class Tool(models.Model):
    # ...existing fields...
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tools",
        null=True,
        blank=True,
    )
```

```python
# permissions.py
from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:     # GET, HEAD, OPTIONS
            return True
        return obj.owner == request.user
```

```python
class ToolViewSet(viewsets.ModelViewSet):
    queryset = Tool.objects.select_related("category", "owner").prefetch_related("tags")
    serializer_class = ToolSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)    # the owner comes from the token, never from the client
```

In `ToolSerializer`, add `owner = serializers.ReadOnlyField(source="owner.username")` and include `"owner"` in `fields`.

```mermaid
flowchart TD
    R["PATCH /api/tools/7/"] --> AU{"Authenticated?"}
    AU -->|No| X1["401 Unauthorized"]
    AU -->|Yes| HP{"has_permission<br/>(can use this endpoint?)"}
    HP -->|No| X2["403 Forbidden"]
    HP -->|Yes| GO["get_object() loads tool 7"]
    GO --> HO{"has_object_permission<br/>(is request.user the owner?)"}
    HO -->|No| X3["403 Forbidden"]
    HO -->|Yes| OK["Update runs, 200 OK"]
```

```mermaid
sequenceDiagram
    participant B as User B
    participant API as Django API
    participant DB as Database
    B->>API: PATCH /api/tools/7/ with B's token
    API->>DB: load tool 7 (owner is User A)
    DB-->>API: tool 7
    API->>API: owner is not User B
    API-->>B: 403 Forbidden
```

**Two kinds of check:**

- `has_permission` runs on every request ("can this user use the endpoint at all?").
- `has_object_permission` runs when a single object is fetched ("can this user touch **this** row?").

**Security habit:** never trust the client to say who owns something. Set `owner` on the server from `request.user`.

You can also limit what a user sees:

```python
def get_queryset(self):
    return Tool.objects.filter(owner=self.request.user)
```

---

### Part 3: Pagination

```python
REST_FRAMEWORK = {
    # ...
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 10,
}
```

Responses now look like this:

```json
{"count": 42, "next": "http://.../api/tools/?page=2", "previous": null, "results": [ ... ]}
```

```mermaid
flowchart LR
    DB[("42 tools")] --> P1["Page 1<br/>tools 1 to 10"]
    DB --> P2["Page 2<br/>tools 11 to 20"]
    DB --> P3["Page 3<br/>tools 21 to 30"]
    DB --> P4["Page 4<br/>tools 31 to 40"]
    DB --> P5["Page 5<br/>tools 41 to 42"]
    P1 -->|"next"| P2
    P2 -->|"next"| P3
```

| Style | URL | Use it for |
|---|---|---|
| `PageNumberPagination` | `?page=2` | Most apps |
| `LimitOffsetPagination` | `?limit=10&offset=20` | When clients control the window |
| `CursorPagination` | `?cursor=abc` | Huge or fast-changing data (feeds) |

Let the client choose the page size, with a cap:

```python
from rest_framework.pagination import PageNumberPagination

class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100

class ToolViewSet(viewsets.ModelViewSet):
    pagination_class = StandardPagination
```

Always give a paginated queryset an **ordering** (`order_by("-created_at")`). Without one, pages can repeat or skip rows.

---

### Part 4: Filtering, searching and ordering

```bash
pipenv install django-filter
```

Add `"django_filters"` to `INSTALLED_APPS`.

```python
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class ToolViewSet(viewsets.ModelViewSet):
    queryset = Tool.objects.select_related("category").prefetch_related("tags").order_by("-created_at")
    serializer_class = ToolSerializer

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["is_active", "category", "tags"]
    search_fields = ["name", "description", "category__name"]
    ordering_fields = ["rating", "created_at", "name"]
    ordering = ["-created_at"]
```

| Feature | Example URL |
|---|---|
| **Filter** (exact match) | `/api/tools/?is_active=true&category=1` |
| **Search** | `/api/tools/?search=cla` |
| **Order** | `/api/tools/?ordering=-rating` |
| **All together** | `/api/tools/?category=1&search=cla&ordering=-rating&page=2` |

**Reading a query URL:**

```text
  /api/tools/?category=1&search=cla&ordering=-rating&page=2
              └───┬────┘ └───┬───┘ └──────┬──────┘ └──┬──┘
              filter      search        order       page number
```

**The order of work on each request:**

```mermaid
flowchart LR
    Q["queryset<br/>Tool.objects.all()"] --> F["Filter backend<br/>category=1"]
    F --> S["SearchFilter<br/>search=cla"]
    S --> O["OrderingFilter<br/>ordering=-rating"]
    O --> PG["Pagination<br/>page=2"]
    PG --> SER["Serializer"]
    SER --> J["JSON response"]
```

For ranges and lookups (like `__gte` from Lesson 4), write a `FilterSet`:

```python
import django_filters
from .models import Tool

class ToolFilter(django_filters.FilterSet):
    min_rating = django_filters.NumberFilter(field_name="rating", lookup_expr="gte")
    max_rating = django_filters.NumberFilter(field_name="rating", lookup_expr="lte")
    name = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Tool
        fields = ["is_active", "category", "min_rating", "max_rating", "name"]
```

```python
class ToolViewSet(viewsets.ModelViewSet):
    filterset_class = ToolFilter       # use this instead of filterset_fields
```

Now `?min_rating=3&name=cl` works. Because the database does the filtering, this also reduces the load on your server.

---

### Part 5: Throttling (rate limiting)

```python
REST_FRAMEWORK = {
    # ...
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {"anon": "100/day", "user": "1000/day"},
}
```

```mermaid
flowchart TD
    R["Request arrives"] --> C["Count this client's<br/>recent requests"]
    C --> L{"Over the limit?"}
    L -->|No| OK["Run the view"]
    L -->|Yes| T["429 Too Many Requests<br/>with Retry-After header"]
```

Going over the limit returns **`429 Too Many Requests`** with a `Retry-After` header, as described in Lesson 8. Use a stricter limit on login endpoints to slow down password guessing.

---

### Part 6: API documentation with drf-spectacular

```bash
pipenv install drf-spectacular
```

```python
# settings.py
INSTALLED_APPS = [..., "drf_spectacular"]

REST_FRAMEWORK = {
    # ...
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Tools API",
    "DESCRIPTION": "API for tools, categories and tags",
    "VERSION": "1.0.0",
}
```

```python
# urls.py
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    # ...
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema")),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema")),
]
```

```mermaid
flowchart LR
    C["Your viewsets,<br/>serializers and permissions"] --> SP["drf-spectacular<br/>reads your code"]
    SP --> OA["OpenAPI schema<br/>/api/schema/"]
    OA --> SW["Swagger UI<br/>/api/docs/"]
    OA --> RD["Redoc<br/>/api/redoc/"]
    OA --> GEN["Generated typed clients<br/>for the frontend"]
```

Open `/api/docs/` for **Swagger UI**: an interactive page listing every endpoint, its fields and its errors, where you can even send test requests. `/api/schema/` is the raw **OpenAPI** file that your frontend team can use to generate typed API clients.

---

### Cheat sheet

| I want... | Use |
|---|---|
| Login for a React or Next.js app | `simplejwt`: `/api/token/` and `/api/token/refresh/` |
| Logged-in users only | `IsAuthenticated` |
| Public read, login to write | `IsAuthenticatedOrReadOnly` |
| Only the owner can edit | A custom `has_object_permission` |
| Set the owner safely | `perform_create` with `serializer.save(owner=request.user)` |
| Pages of results | `PAGE_SIZE` + `PageNumberPagination` |
| `?field=value` filters | `django-filter` (`filterset_fields` or a `FilterSet`) |
| `?search=` and `?ordering=` | `SearchFilter`, `OrderingFilter` |
| Rate limits | `DEFAULT_THROTTLE_RATES` |
| Swagger docs | `drf-spectacular` |

### Practice

1. Install simplejwt, add the token URLs, and log in with `curl`. Copy the access token.
2. Call a protected endpoint without a token (expect `401`), then with a token (expect `200`).
3. Build the register endpoint, create a user through the API, and log in as that user.
4. Switch the default permission to `IsAuthenticatedOrReadOnly` and confirm an anonymous POST fails.
5. Add the `owner` field and `IsOwnerOrReadOnly`. Create two users and check that user B cannot edit user A's tool (`403`).
6. Turn on pagination with `PAGE_SIZE = 5` and visit `?page=2`.
7. Add `django-filter`, search and ordering. Try `?search=`, `?ordering=-rating` and `?min_rating=3`.
8. Set a low throttle (like `5/minute`), trigger a `429`, then restore it.
9. Open `/api/docs/` and test an endpoint from Swagger UI.
10. Draw a Mermaid sequence diagram of a user registering, logging in, creating a tool and failing to edit someone else's tool.

---

## Lesson 11: Connecting a React or Next.js frontend

Your Django API runs on one address and your frontend on another. This lesson makes them talk safely.

> **Version notes:** at the time of writing, the `django-cors-headers` package page lists support for Django 4.2 to 6.0, and the current Next.js docs I found are for Next.js 16.x, which needs Node.js 20.9 or newer. If you use a newer Django or different tools, check their release notes.

```mermaid
flowchart LR
    B["Browser"] --> N["Next.js or React<br/>http://localhost:3000<br/>pages and UI"]
    B -->|"calls the API"| D["Django API<br/>http://127.0.0.1:8000<br/>data and rules"]
    D --> DB[("Database")]
```

Those are two different **origins**, so the browser blocks the frontend from calling the API until Django says it is allowed. That rule is **CORS**.

---

### Part 1: CORS properly

An **origin** is `scheme + host + port`:

```text
  http://localhost:3000
  └─┬─┘  └───┬───┘ └┬─┘
 scheme    host   port
```

These are all **different** origins:

| Address | Why it differs |
|---|---|
| `http://localhost:3000` | Your frontend |
| `http://localhost:8000` | Different port (your API) |
| `https://localhost:3000` | Different scheme |
| `http://127.0.0.1:3000` | Different host, even though it is the same machine |

**The browser enforces CORS, not Django.** `curl` and server-to-server calls ignore it. It protects the *user's browser*, not your API, so you still need authentication.

#### Simple requests vs preflight

A few plain requests go straight through. But a request with `Content-Type: application/json`, an `Authorization` header, or a method like PUT, PATCH or DELETE triggers a **preflight**: the browser first asks permission with an `OPTIONS` request.

```mermaid
flowchart TD
    R["Browser is about to call an API<br/>on a different origin"] --> Q{"Plain GET, HEAD or POST<br/>with only basic headers<br/>and a form content type?"}
    Q -->|Yes| S["Simple request:<br/>sent straight away"]
    Q -->|"No: JSON body, Authorization<br/>header, PUT, PATCH or DELETE"| P["Preflight:<br/>OPTIONS request first"]
    P --> A{"Server allows<br/>origin, method and headers?"}
    A -->|Yes| REAL["Browser sends the real request"]
    A -->|No| BLOCK["Request blocked<br/>CORS error in the console"]
```

```mermaid
sequenceDiagram
    participant B as Browser (localhost:3000)
    participant D as Django (127.0.0.1:8000)
    B->>D: OPTIONS /api/tools/ (Origin, requested method and headers)
    D-->>B: 204 with Access-Control-Allow-Origin, Methods and Headers
    Note over B: Browser checks the answer
    B->>D: POST /api/tools/ with JSON body and Authorization header
    D-->>B: 201 Created with Access-Control-Allow-Origin
```

Almost every call from a JWT-based frontend is preflighted, so this must work.

---

### Part 2: Configure Django with `django-cors-headers`

```bash
pipenv install django-cors-headers
```

```python
# settings.py
INSTALLED_APPS = [
    # ...
    "corsheaders",          # keep the trailing comma
    "rest_framework",
    # ...
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",      # as high as possible
    "django.middleware.security.SecurityMiddleware",
    # ...the rest, including CommonMiddleware...
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
```

```mermaid
flowchart LR
    REQ["Incoming request"] --> C["CorsMiddleware<br/>(first in the list)"]
    C -->|"OPTIONS preflight"| ANS["Answers immediately<br/>with the CORS headers"]
    C -->|"real request"| M["Other middleware<br/>CommonMiddleware, auth..."]
    M --> V["Your view"]
    V --> C2["CorsMiddleware adds<br/>CORS headers to the response"]
    C2 --> OUT["Response to the browser"]
```

`CorsMiddleware` must sit **high in the list**, above any middleware that can create responses (like `CommonMiddleware` or WhiteNoise). Otherwise those responses go out without CORS headers.

Rules for origins:

- Include the **scheme** (`http://`) and **no trailing slash**.
- Never use `CORS_ALLOW_ALL_ORIGINS = True` outside quick experiments.
- The default allowed headers already include `authorization` and `content-type`, so you do not need to list them.
- In production, read the list from an environment variable so you can change it without editing code.

---

### Part 3: Create the frontend

For Next.js:

```bash
npx create-next-app@latest my-app --yes
cd my-app
npm run dev
```

Use the **App Router** and TypeScript. Open http://localhost:3000. For plain React, use Vite (`npm create vite@latest`); the `fetch` code below is the same.

Keep the API address in an environment file, `.env.local`:

```text
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

`NEXT_PUBLIC_` variables are **visible in the browser**, so never put secrets there. (In Vite the prefix is `VITE_`.) Restart the dev server after changing `.env.local`.

API paths below are written as `/api/tools/`. If your API lives under `/playground/api/...`, adjust the paths.

---

### Part 4: Reading data

#### In a client component (runs in the browser)

```tsx
"use client";
import { useEffect, useState } from "react";

type Tool = { id: number; name: string; rating: number; category: { id: number; name: string } | null };
type Page<T> = { count: number; next: string | null; previous: string | null; results: T[] };

export default function ToolsPage() {
  const [tools, setTools] = useState<Tool[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/tools/`)
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json() as Promise<Page<Tool>>;
      })
      .then((data) => setTools(data.results))      // Lesson 10: paginated, so use .results
      .catch(() => setError("Could not load tools."))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p>Loading...</p>;
  if (error) return <p>{error}</p>;
  return (
    <ul>
      {tools.map((t) => (
        <li key={t.id}>{t.name} ({t.category?.name ?? "no category"})</li>
      ))}
    </ul>
  );
}
```

**`fetch` does not throw on 404 or 500.** It only fails on network errors. Always check `res.ok`.

#### In a server component (runs on the Next.js server)

```tsx
export default async function Page() {
  const res = await fetch(`${process.env.API_URL}/api/tools/`, { cache: "no-store" });
  if (!res.ok) throw new Error("Failed to load tools");
  const data = await res.json();
  return <ul>{data.results.map((t: any) => <li key={t.id}>{t.name}</li>)}</ul>;
}
```

Put `API_URL=http://127.0.0.1:8000` in `.env.local` (without `NEXT_PUBLIC_`).

```mermaid
flowchart TD
    subgraph CC["Client component"]
        B1["Browser"] -->|"fetch: cross-origin"| D1["Django"]
        N1["CORS rules apply"]
    end
    subgraph SC["Server component"]
        B2["Browser"] --> NX["Next.js server"]
        NX -->|"fetch: server to server"| D2["Django"]
        N2["No CORS check"]
    end
```

CORS only matters for requests **made by the browser**. A server-to-server call from Next.js is not checked.

---

### Part 5: Login and a fetch wrapper that refreshes tokens

This version keeps tokens in `localStorage`, which is easy for learning. Safer options are in Part 6. It assumes the token URLs are at the project level (`/api/token/`).

```ts
// lib/api.ts
const API = process.env.NEXT_PUBLIC_API_URL!;

export class ApiError extends Error {
  constructor(public status: number, public data: unknown) {
    super(`API error ${status}`);
  }
}

export async function login(username: string, password: string) {
  const res = await fetch(`${API}/api/token/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  if (!res.ok) throw new ApiError(res.status, await res.json().catch(() => null));
  const { access, refresh } = await res.json();
  localStorage.setItem("access", access);
  localStorage.setItem("refresh", refresh);
}

async function refreshAccess(): Promise<string | null> {
  const refresh = localStorage.getItem("refresh");
  if (!refresh) return null;
  const res = await fetch(`${API}/api/token/refresh/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh }),
  });
  if (!res.ok) {
    localStorage.removeItem("access");
    localStorage.removeItem("refresh");
    return null;                                   // logged out: send the user to /login
  }
  const { access } = await res.json();
  localStorage.setItem("access", access);
  return access;
}

export async function apiFetch(path: string, options: RequestInit = {}) {
  const send = (token: string | null) =>
    fetch(`${API}${path}`, {
      ...options,
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
    });

  let res = await send(localStorage.getItem("access"));
  if (res.status === 401) {                        // access token expired
    const newToken = await refreshAccess();
    if (newToken) res = await send(newToken);      // retry once
  }
  if (!res.ok) throw new ApiError(res.status, await res.json().catch(() => null));
  return res.status === 204 ? null : res.json();
}
```

This is exactly the JWT flow from Lesson 10, automated:

```mermaid
flowchart TD
    A["apiFetch('/api/tools/')"] --> B["Send request with<br/>Authorization: Bearer access"]
    B --> C{"Status?"}
    C -->|"2xx"| OK["Return the JSON"]
    C -->|"401"| R["POST /api/token/refresh/<br/>with the refresh token"]
    R --> R2{"Refresh worked?"}
    R2 -->|Yes| RETRY["Save the new access token<br/>and retry the request once"]
    R2 -->|No| OUT["Clear tokens<br/>redirect to /login"]
    RETRY --> OK
    C -->|"400, 403, 404, 500"| ERR["Throw ApiError<br/>with status and JSON body"]
```

#### Creating data and showing DRF's validation errors

```tsx
const [fieldErrors, setFieldErrors] = useState<Record<string, string[]>>({});

async function addTool(e: React.FormEvent<HTMLFormElement>) {
  e.preventDefault();
  const form = new FormData(e.currentTarget);
  try {
    const tool = await apiFetch("/api/tools/", {
      method: "POST",
      body: JSON.stringify({ name: form.get("name"), rating: Number(form.get("rating")) }),
    });
    setTools((prev) => [tool, ...prev]);
    setFieldErrors({});
  } catch (err) {
    if (err instanceof ApiError && err.status === 400) {
      setFieldErrors(err.data as Record<string, string[]>);   // e.g. {"rating": ["Rating must be..."]}
    } else if (err instanceof ApiError && err.status === 401) {
      // not logged in: redirect to /login
    }
  }
}
```

Show `fieldErrors.name?.[0]` under each input. The `{"field": ["message"]}` shape is exactly what DRF's serializer returned in Lesson 9.

---

### Part 6: Where to keep tokens

| Option | Pros | Cons |
|---|---|---|
| `localStorage` | Easy, survives a refresh | Any injected script (XSS) can read it |
| In memory only (a variable) | Safer from XSS | Lost on page refresh |
| **`httpOnly` cookie** | JavaScript cannot read it | Needs CSRF thought and more setup |

A good production pattern with Next.js: the browser talks only to **Next.js**, and Next.js talks to Django. Your Next.js server keeps the tokens in `httpOnly` cookies.

```mermaid
sequenceDiagram
    participant B as Browser
    participant N as Next.js server
    participant D as Django API
    B->>N: POST /api/login with username and password
    N->>D: POST /api/token/
    D-->>N: access and refresh tokens
    N-->>B: Set-Cookie httpOnly (tokens never visible to JavaScript)
    B->>N: GET /dashboard (cookie sent automatically)
    N->>D: GET /api/tools/ with Authorization Bearer from the cookie
    D-->>N: JSON data
    N-->>B: Rendered page
```

```ts
// app/api/login/route.ts  (runs on the Next.js server)
import { cookies } from "next/headers";

export async function POST(request: Request) {
  const body = await request.json();
  const res = await fetch(`${process.env.API_URL}/api/token/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) return Response.json({ detail: "Invalid credentials" }, { status: 401 });

  const { access, refresh } = await res.json();
  const store = await cookies();
  store.set("access", access, { httpOnly: true, secure: true, sameSite: "lax", path: "/" });
  store.set("refresh", refresh, { httpOnly: true, secure: true, sameSite: "lax", path: "/" });
  return Response.json({ ok: true });
}
```

A bonus: if the browser only talks to the same origin as Next.js, **CORS is not needed at all**. You can get the same effect in development with a proxy rewrite:

```ts
// next.config.ts
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  skipTrailingSlashRedirect: true,       // Django URLs end with /, do not let Next strip it
  async rewrites() {
    return [{ source: "/backend/:path*", destination: "http://127.0.0.1:8000/:path*" }];
  },
};
export default nextConfig;
```

Now the browser calls `/backend/api/tools/` on port 3000, and Next.js forwards it to Django.

Using cookies directly between two origins is also possible. You would need `credentials: "include"` in `fetch`, `CORS_ALLOW_CREDENTIALS = True`, an explicit origin list (no wildcard) and CSRF settings. It is more fiddly, so the Next.js approach above is usually simpler.

---

### Part 7: Debugging CORS

Open the browser's **Network tab** and **Console**, and follow this flow:

```mermaid
flowchart TD
    S["Request fails in the browser"] --> Q1{"Does it work with curl<br/>or in Swagger or Postman?"}
    Q1 -->|"No"| F1["Not a CORS problem:<br/>fix the API, URL or auth first"]
    Q1 -->|"Yes"| Q2{"Is the Origin exactly in<br/>CORS_ALLOWED_ORIGINS?<br/>scheme, host and port"}
    Q2 -->|"No"| F2["Add it, with http:// and no trailing slash,<br/>then restart Django"]
    Q2 -->|"Yes"| Q3{"Is CorsMiddleware<br/>near the top of MIDDLEWARE?"}
    Q3 -->|"No"| F3["Move it above CommonMiddleware"]
    Q3 -->|"Yes"| Q4{"Does the OPTIONS request<br/>redirect (301 or 308)?"}
    Q4 -->|"Yes"| F4["Use the trailing slash in the URL<br/>and set skipTrailingSlashRedirect if proxying"]
    Q4 -->|"No"| F5["Check the Django terminal for a 500:<br/>a server error can look like a CORS error"]
```

| Symptom | Usual cause | Fix |
|---|---|---|
| "No 'Access-Control-Allow-Origin' header" | Origin not in `CORS_ALLOWED_ORIGINS`, or middleware missing | Add the exact origin and restart Django |
| Works in `curl`, fails in the browser | CORS is a browser-only rule | Fix Django's CORS settings |
| Preflight fails or redirects | The URL lacks the trailing `/` and Django redirected | Always use the trailing slash (`/api/tools/`) |
| A CORS error hides the real error | A `500` on the server can look like a CORS failure | Read the Django terminal log and the Network tab |
| Wildcard with cookies is rejected | Browsers forbid `*` together with credentials | List the exact origins |
| Mixed content blocked | An HTTPS page is calling an HTTP API | Use HTTPS on both |
| Origin added but still blocked | Trailing slash or missing `http://` in the setting | Use `http://localhost:3000` exactly |

---

### Cheat sheet

| I want... | Do this |
|---|---|
| The browser to call my API | `django-cors-headers` + `CORS_ALLOWED_ORIGINS` |
| Fetch data in a page | Client `fetch` in `useEffect`, or a server component |
| Know if a call failed | Check `res.ok` (fetch does not throw on 4xx or 5xx) |
| Log in | `POST /api/token/`, store the tokens |
| Stay logged in | On `401`, call `/api/token/refresh/` and retry |
| Show form errors | Read DRF's `{"field": ["message"]}` JSON on a `400` |
| Safer token storage | `httpOnly` cookies set by Next.js |
| Avoid CORS in development | Proxy through Next.js `rewrites` |

### Practice

1. Install `django-cors-headers` and set the middleware and origins.
2. Create a Next.js app and list tools from your API (remember `.results`).
3. Remove the origin from `CORS_ALLOWED_ORIGINS`, watch the error in the console, then fix it.
4. Build a login form that calls `/api/token/` and stores the tokens.
5. Add the `apiFetch` wrapper and create a tool from a form, showing field errors from a `400`.
6. Set the access token lifetime to 1 minute, wait, and watch the automatic refresh in the Network tab.
7. Show a "Not logged in" message when a request returns `401` and the refresh fails.
8. Build a server component that lists tools, and notice it needs no CORS setup.
9. (Stretch) Switch to the `rewrites` proxy and call `/backend/api/tools/` from the browser.
10. Draw a Mermaid sequence diagram of your own login, list and create flow, from the browser to the database.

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
| Counts from `annotate(Count(...))` are too big | Counting two relations in one query multiplies rows | Add `distinct=True` inside `Count()` |
| Page gets slower as data grows | N+1 queries in a loop or template | Use `select_related` and `prefetch_related` |
| My model is missing from the admin | It is not registered | Add `@admin.register(Model)` in `<app>/admin.py` |
| Cannot log in to `/admin/` | The user is not staff, or no superuser exists | Run `createsuperuser`, or tick **Staff status** |
| Admin shows "Categorys" | Django adds an "s" by default | Set `verbose_name_plural` in the model's `Meta` |
| `405 Method Not Allowed` | The URL does not accept that HTTP method | Use the right method, or allow it in the view |
| `403 Forbidden` on a POST (CSRF) | Django's CSRF check rejected a form or session request | Send the CSRF token, or use token authentication for APIs |
| `TypeError: In order to allow non-dict objects to be serialized set the safe parameter to False` | `JsonResponse` was given a list | Use `JsonResponse(data, safe=False)` |
| CORS error in the browser console | The API did not allow the frontend's origin | Configure `django-cors-headers` with the allowed origins |
| `401` vs `403` confusion | They mean different things | `401` = not authenticated, `403` = not allowed |
| `No module named 'rest_framework'` | DRF is not installed in the active environment, or not in `INSTALLED_APPS` | Install it (`pipenv install djangorestframework`) and add `"rest_framework"` |
| `400` with `"This field is required."` | A required field is missing from the JSON body | Send the field, or make it optional or give it a default |
| `AttributeError` saying a serializer field might be named incorrectly | A field name in the serializer does not match the model | Fix the field name or the `source=` |
| The category is ignored on create | The nested `category` is read-only | Send `category_id` instead |
| Anyone can edit the API | DRF's default permission allows everyone | Set `DEFAULT_PERMISSION_CLASSES` (see Lessons 9 and 10) |
| `401` with "Given token not valid for any token type" | The access token is expired, wrong, or sent without `Bearer ` | Refresh the token or log in again, and send `Authorization: Bearer <access>` |
| `403` "You do not have permission to perform this action" | You are logged in but not allowed | Check the permission classes and object ownership |
| Login fails for a user created in code | `User.objects.create` stored the password as plain text | Use `create_user` or `create_superuser` |
| `UnorderedObjectListWarning` | Paginating a queryset with no ordering | Add `.order_by(...)` or an `ordering` attribute |
| `?category=1` filter is ignored | `django_filters` is not installed or not in `INSTALLED_APPS` | Install it, add `"django_filters"`, and set `filter_backends` |
| `429 Too Many Requests` | You hit the throttle limit | Wait for the `Retry-After` time, or raise the rate in development |
| Preflight (`OPTIONS`) request redirects with `301` or `308` | The URL is missing its trailing slash | Use `/api/tools/`, and set `skipTrailingSlashRedirect` if proxying through Next.js |
| `fetch` did not throw, but the data is an error | `fetch` only fails on network errors, not on 4xx or 5xx | Check `res.ok` or `res.status` |
| `process.env.NEXT_PUBLIC_API_URL` is `undefined` | Missing from `.env.local`, or the dev server was not restarted | Add it, then restart `npm run dev` |
| `ModuleNotFoundError: No module named 'corsheaders'` | Not installed, or a missing comma in `INSTALLED_APPS` | Install `django-cors-headers` and check the commas |
| The list shows nothing in React | The API is paginated, so the array is in `data.results` | Use `data.results` |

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
| **ForeignKey** | A column that points to a row in another table (one-to-many) |
| **Many-to-many** | A relationship where both sides can have many of the other |
| **Join table** | The hidden middle table that stores many-to-many pairs |
| **on_delete** | What to do with related rows when the row they point to is deleted |
| **related_name** | The name used to go backward across a relationship |
| **N+1 problem** | Running one extra query per row because related data was not fetched together |
| **Origin** | The scheme, host and port of a web address (for example `http://localhost:3000`) |
| **Preflight** | An `OPTIONS` request the browser sends first to ask a server if a cross-origin request is allowed |
| **httpOnly cookie** | A cookie that JavaScript cannot read, which makes it safer for tokens |
| **Proxy / rewrite** | Forwarding a request from one server to another so the browser stays on one origin |
| **Environment variable** | A setting kept outside the code, such as an API address (`NEXT_PUBLIC_API_URL`) |
| **Access token** | A short-lived token that proves who you are on each request |
| **Refresh token** | A longer-lived token used only to get a new access token |
| **Permission class** | A rule that decides whether a user may do something |
| **Filter backend** | A plug-in that applies `?filters`, search or ordering to a queryset |
| **Swagger UI** | An interactive web page generated from an OpenAPI schema |
| **DRF (Django REST Framework)** | A toolkit for building web APIs in Django |
| **Serializer** | Converts model objects to JSON and back, and validates incoming data |
| **ViewSet** | A class that groups all the actions (list, create, retrieve...) for one resource |
| **Router** | Generates the URLs for a ViewSet automatically |
| **Mixin** | A small building block that adds one behavior (like `create`) to a view |
| **Browsable API** | DRF's clickable HTML page for exploring and testing endpoints |
| **API** | A contract that lets one piece of software ask another to do things |
| **HTTP / HTTPS** | The rules for web messages (HTTPS adds encryption) |
| **Endpoint** | One URL of an API, such as `/api/tools/` |
| **JSON** | A text format for data made of objects, lists, strings and numbers |
| **REST / RESTful** | An API style built on resources, URLs and HTTP methods |
| **SOAP** | A strict, XML-based API protocol, common in enterprise systems |
| **GraphQL** | A query language where the client chooses exactly which fields it wants |
| **gRPC** | A fast, binary, HTTP/2-based way to call functions on another server |
| **WebSocket** | A long-lived two-way connection between client and server |
| **SSE (Server-Sent Events)** | A one-way live stream from server to browser over HTTP |
| **Webhook** | A callback: another service sends an HTTP request to your URL when an event happens |
| **RPC** | Remote Procedure Call: calling a named function on another machine |
| **Idempotent** | Repeating the request has the same effect as doing it once |
| **Status code** | A three-digit number saying how a request went (200, 404, 500...) |
| **Serialization** | Converting objects into JSON (or another format) to send them |
| **Authentication** | Proving who you are |
| **Authorization** | Deciding what you are allowed to do |
| **JWT** | A signed token that carries user information |
| **OAuth 2.0** | A way to let an app access your data without your password |
| **CORS** | Browser rules about calling an API on a different origin |
| **Rate limiting** | Capping how many requests a client can make |
| **Pagination** | Returning big lists in pages |
| **OpenAPI / Swagger** | A standard file and tools for documenting an API |
| **Admin panel** | Django's built-in web control room for managing your data |
| **Superuser** | An account that can do everything in the admin |
| **ModelAdmin** | A class that customizes how a model looks in the admin |
| **Inline** | Related rows edited on the same admin page as their parent |
| **Aggregation** | Asking the database for one summary value (count, average, sum...) |
| **annotate** | Adds a calculated value to every row of a QuerySet |
| **F expression** | Refers to a column's own value inside a query |
| **select_related** | Fetches a related row in the same query (JOIN) |
| **prefetch_related** | Fetches related rows in one extra query and joins them in Python |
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
- [x] Model relationships: `ForeignKey`, `ManyToManyField`, `OneToOneField`, `on_delete`, `related_name`
- [x] Aggregation (`aggregate`, `annotate`, `F`) and fixing N+1 with `select_related` / `prefetch_related`
- [x] The admin panel: superuser, `ModelAdmin`, filters, search, inlines, actions, permissions
- [x] APIs explained: HTTP, REST, SOAP, GraphQL, gRPC, WebSocket, SSE, webhooks, RPC, authentication, CORS, versioning
- [x] A first JSON API with `JsonResponse`
- [x] REST APIs with Django REST Framework: serializers, validation, `@api_view`, generic views, `ModelViewSet`, routers, `@action`
- [x] API security and polish: JWT login, registration, permissions (including owner-only), pagination, filtering, search, ordering, throttling, Swagger docs
- [x] Frontend integration: CORS, preflight, `django-cors-headers`, `fetch` from React / Next.js, login with token refresh, safer token storage, proxying

### Coming next

- [ ] A complete mini project (a REST API backend for a frontend app)
- [ ] Testing
- [ ] Deployment

Skipped on purpose: static files, CSS and server-rendered forms, since real projects here use a frontend framework like React or Next.js.

---

Found a mistake or want to add something? Open an issue or a pull request.