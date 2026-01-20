from django.shortcuts import redirect, render
from .models import Student
# Create your views here.


def home(request):
    return render(request, 'home.html')

def register(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')

        print(name, age, email)

        Student.objects.create(
            name=name,
            age=age,
            email=email
        )
        return redirect('studentRecord')
    return render(request, 'register.html')

def recycle(request):
    deleted_students = Student.objects.filter(is_deleted=True).order_by('name')
    return render(request, 'recycle.html', {'deleted_students': deleted_students})



def studentRecord(request):
    students = Student.objects.filter(is_deleted=False).order_by('name')
    return render(request, 'studentRecord.html', {'students': students})


def delete_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        student.is_deleted = True
        student.save()
        return redirect('studentRecord')
    except Student.DoesNotExist:
        return redirect('studentRecord')

def edit_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return redirect('studentRecord')
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.save()
        return redirect('studentRecord')
    return render(request, 'edit.html', {'student': student})

def recycle(request):
    deleted_students = Student.objects.filter(is_deleted=True).order_by('name')
    return render(request, 'recycle.html', {'deleted_students': deleted_students})

def restore_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        student.is_deleted = False
        student.save()
        return redirect('recycle')
    except Student.DoesNotExist:
        return redirect('recycle')
    return redirect('recycle')  