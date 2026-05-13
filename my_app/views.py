from django.http import HttpResponse
from django.shortcuts import render, redirect
# from .models import Employee

# Create your views here.

data=[]

def add(request):
    if request.method == "POST":
        Name = request.POST.get("Name")
        Course = request.POST.get("Course")
        Description = request.POST.get("Description")

        new_id = len(data) + 1

        data.append({
            'id': new_id,
            'Name': Name,
            'Course': Course,
            'Description': Description
        })
        # print(Name, Course, Description)
        return redirect("/")
    return render(request, 'add.html')

def read(request):
    return render(request,"read.html",{"data":data})

def update(request, id):
    item = next((x for x in data if x['id'] == int(id)), None)

    if request.method == "POST":
        item['Name'] = request.POST.get('Name')
        item['Course'] = request.POST.get('Course')
        item['Description'] = request.POST.get('Description')
        return redirect('/')

    return render(request, 'update.html', {'item': item})

def delete(request, id):
    global data

    item = next((x for x in data if x['id'] == int(id)), None)

    data.remove(item)
    return redirect('/')

