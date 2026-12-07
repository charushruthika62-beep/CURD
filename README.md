# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
students/models.py
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.IntegerField()
    department = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name
2. views.py
Location: students/views.py
2. views.py
Location: students/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html',
                  {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        roll_number = request.POST['roll_number']
        department = request.POST['department']
        email = request.POST['email']

        Student.objects.create(
            name=name,
            roll_number=roll_number,
            department=department,
            email=email
        )
        return redirect('student_list')

    return render(request, 'add_student.html')

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.roll_number = request.POST['roll_number']
        student.department = request.POST['department']
        student.email = request.POST['email']
        student.save()
        return redirect('student_list')

    return render(request, 'edit_student.html',
                  {'student': student})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()

    return redirect('student_list')



3. students/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add/', views.add_student, name='add_student'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
]
4. Project urls.py
Location: studentproject/studentproject/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]
5. HTML Templates
Write these three HTML files also:
- student_list.html
- add_student.html
- edit_student.html
Use the same HTML code we created in the previous steps.
6. settings.py
Add your application inside INSTALLED_APPS:
'students',




 


## OUTPUT
<img width="1037" height="347" alt="image" src="https://github.com/user-attachments/assets/9c07d4ad-0648-43b4-9ec4-c8a385b316fb" />



## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


