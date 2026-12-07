from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# READ
def home(request):
    students = Student.objects.all()
    return render(request, 'students/home.html', {'students': students})

# CREATE
def add(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        Student.objects.create(name=name, email=email)
        return redirect('home')
    return render(request, 'students/add.html')

# UPDATE
def update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.save()
        return redirect('home')

    return render(request, 'students/update.html', {'student': student})

# DELETE
def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')