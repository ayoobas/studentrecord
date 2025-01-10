from django.shortcuts import render
from .models import Student
from django.contrib import messages
from django.db.models import Q

def index(request):
    students = Student.objects.all()
    query = ""

    if request.method == "POST":
        if "add" in request.POST:
            name = request.POST.get("name")
            email = request.POST.get("email")
            address = request.POST.get("address")
            age = request.POST.get("age")
            std_class = request.POST.get("stdclass")
            dob = request.POST.get("dob")
            class_teacher = request.POST.get("cteacher")
            Student.objects.create(name = name, email=email, address = address, age = age, std_class = std_class, 
                                   dob = dob , class_teacher = class_teacher)
            messages.success(request, "student added successfully")
        elif "update" in request.POST:
            id = request.POST.get("id")
            name = request.POST.get("name")
            email = request.POST.get("email")
            address = request.POST.get("address")
            age = request.POST.get("age")
            std_class = request.POST.get("stdclass")
            dob = request.POST.get("dob")
            class_teacher = request.POST.get("cteacher")
#create an update_student object and add the updates to it 

            update_student = Student.objects.get(id =id)
            update_student.name = name
            update_student.email = email
            update_student.address = address
            update_student.age = age
            update_student.std_class = std_class
            update_student.dob = dob
            update_student.class_teacher = class_teacher
            update_student.save()
            messages.success(request, "student Updated Successfully")
        elif "delete" in request.POST:
            id = request.POST.get("id")
            Student.objects.get(id = id).delete()
            messages.success(request, "Student Delete successfuly")
        elif "search" in request.POST:
            query = request.POST.get("searchquery")
            students = Student.objects.filter(Q(name__icontains = query) | Q(email__icontains=query))
            print("students", students)

    context = {"students": students, "query": query} #query was used for search
    return render(request, 'index.html', context = context)
