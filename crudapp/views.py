from multiprocessing import context
from urllib import request


from django.shortcuts import render, redirect
from .models import Student

# Create your views here.
def index(request):
    data = Student.objects.all()
    context = {'data': data}
    return render(request, 'index.html', context)
def insertdata(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']
        email = request.POST['email']
        gender = request.POST['gender']
        student = Student(name=name, age=age, email=email, gender=gender)
        student.save()
        return redirect('index')
    return render(request, 'index.html')

def updatedata(request, id):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        gender = request.POST.get('gender')

        edit = Student.objects.get(id=id)
        edit.name = name
        edit.age = age
        edit.email = email
        edit.gender = gender
        edit.save()
        return redirect('index')
    d = Student.objects.get(id=id)
    context = {'d': d}
    return render(request, 'edit.html', context)

def deletedata(request, id):
    d = Student.objects.get(id=id)
    d.delete()
    return redirect('index')

