# Ex 03 - CRUD Web Application using Django and HTML
## DATE:02-12-2026
## AIM:
To develop a simple CRUD (Create, Read, Update, and Delete) web application using Djaango and HTML to manage student records.

## PROCEDURE:
1. Fork and clone the GitHub repository.
2. Create a Django project (`studentcrud`) and application (`students`).
3. Create the `Student` model (name, email) and run the migrations.
4. Write the views for Create, Read, Update and Delete.
5. Configure the URLs and create the HTML templates.
6. Run the server and test all four operations.
7. Push the source code and output screenshots to GitHub.

## PROGRAM:

### models.py
```python
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name
```

### views.py
```python
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Student


def home(request):
    students = Student.objects.all().order_by("id")
    return render(request, "students/home.html", {"students": students})


def add(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        if name and email:
            Student.objects.create(name=name, email=email)
    return redirect("home")


def update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST.get("name", "").strip()
        student.email = request.POST.get("email", "").strip()
        student.save()
        return redirect("home")
    return render(request, "students/update.html", {"student": student})


@require_POST
def delete(request, id):
    get_object_or_404(Student, id=id).delete()
    return redirect("home")
```

### urls.py
```python
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("add/", views.add, name="add"),
    path("update/<int:id>/", views.update, name="update"),
    path("delete/<int:id>/", views.delete, name="delete"),
]
```

# OUTPUT:

### Home Page:
<img width="882" height="811" alt="image" src="https://github.com/user-attachments/assets/3f0bda6b-42fd-4ac4-84fd-a0d5dfee502b" />


### Update Student:
<img width="880" height="737" alt="image" src="https://github.com/user-attachments/assets/35fe827c-75b8-475a-ba60-0f67caef73fd" />


### Aftet delete:
<img width="877" height="863" alt="image" src="https://github.com/user-attachments/assets/1378805d-03c6-4bce-8452-0c30b77ababa" />

## RESULT:
The CRUD (Create, Read, Update and Delete) web application using Django and HTML was developed and executed successfully.
