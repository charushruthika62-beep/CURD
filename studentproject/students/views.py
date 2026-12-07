from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Read student records
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

# Create student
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

# Update student
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.roll_number = request.POST['roll_number']
        student.department = request.POST['department']
        student.email = request.POST['email']
        student.save()
        return redirect('student_list')

    return render(request, 'edit_student.html', {'student': student})

# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()

    return redirect('student_list')