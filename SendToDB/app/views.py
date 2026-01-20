from django.shortcuts import render
from django.http import HttpResponse

from app.models import Student

# # Create your views here.
def home(request):
    if request.method == "POST":
        data=request.POST
        name=data['firstname']
        naame =data['lastname']
        number=data['phonenumber']
        password=data['password']
        email=data['email']
        address=data['address']
        city=data['city']   
        state=data['state']
        zip_code=data['zip_code']   
        var=Student(firstname=name,lastname=naame,number=number,password=password,email=email,address=address,city=city,state=state,zip_code=zip_code)
        var.save()
        return HttpResponse("Data submitted successfully")
    return render(request,"home.html")



def show(request):
    students = Student.objects.all()
    return render(request, "show.html", {'students': students})