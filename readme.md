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
14. [Seeding data (seeders)](#seeding-data-seeders)
15. [Common errors and fixes](#common-errors-and-fixes)
16. [Glossary](#glossary)
17. [Checklist and roadmap](#checklist-and-roadmap)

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

### Coming next

- [ ] APIs explained: what an API is, types of APIs (REST, GraphQL, gRPC, WebSocket, webhooks)
- [ ] Building REST APIs with Django REST Framework (serializers, views, viewsets, routers)
- [ ] API authentication (sessions, tokens, JWT) and permissions
- [ ] Pagination, filtering, searching and API documentation
- [ ] CORS and connecting a React / Next.js frontend
- [ ] A complete mini project (a REST API backend for a frontend app)
- [ ] Testing
- [ ] Deployment

Skipped on purpose: static files, CSS and server-rendered forms, since real projects here use a frontend framework like React or Next.js.

---

Found a mistake or want to add something? Open an issue or a pull request.