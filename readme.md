# Django

Django is a Python framework for building web apps. It comes with database tools, user login and an admin panel built in.

**The Big Picture**

1. *Model*: your data (database tables written as Python classes)
2. *View*: The logic that handle the request.
3. *Template*: The HTML that user sees
4. *URLconf*: Maps each url to a view.

A request flows like this: *URL → View → Model (if data is needed) → Template → Response*


### Lesson No. 1

Setting Environment

```bash
makdir mysite && cd mysite
pip3 install pipenv
pipenv install django
pipenv shell
source venv/bin/activate 
```

Creating the project
``` django-admin startproject <your-project> .``` 

Starting the Server
``` python manage.py runserver ```

A **project** is a whole website. 
An **App** is one feature inside it. 

**Here is how to create an app**
``` django-admin startapp <your-app> ```

Register the app in `<your-project>/settings.py`

```python
INSTALLED_APPS = [
    # ...the existing entries stay here
    "your-app",
]```


Write a view in `<your-app>/views.py`
```python
from django.http import HttpResponse

def say_hello(request):
  return HttpResponse("Hello World !! ")

```

Connect url with view. Create `<your-app>/urls.py` 
```python

from django.urls import path
from . import views

urlpatterns = [
  path("hello/" , view.say_hello)
]
```

Now connect `<your-app>/urls.py` with `<your-project>/urls.py`

Import the include() function: `from django.urls import include, path`

```python

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("your-path/" , include('<your-app>.urls'))
]

```

How to render HTML template. First write `template/hello.html`
```html
{% if name %}
<h1>Hello {{name}}</h1>
{% else %}
<h1> Hello to the world !! </h1>
{% endif %}
```

Then go to the `<your-app>/views.py` and return the `render` function
```python

from django.shortcuts import render
from django.http import HttpResponse


def say_hello(request):
    return render(request , 'hello.html' , {'name' : 'mustafa'})
    # return HttpResponse("Hello World")
```


