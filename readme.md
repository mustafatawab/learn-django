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

 
