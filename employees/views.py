from django.shortcuts import render,redirect
from .models import Employee
# Create your views here.

def employee_list(request):
    employees = Employee.objects.all()

    return render(request,'employee_list.html',{'employees' : employees})

def employee_add(request):

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        department = request.POST['department']
        salary = request.POST['salary']
        Employee.objects.create(
            name=name,
            email=email,
            phone=phone,
            department=department,
            salary=salary
        )
        return redirect('employee_list')
    return render(request,'employee_add.html')


def employee_edit(request,id):
    employee = Employee.objects.get(id=id)
    if request.method == 'POST':
        employee.name = request.POST['name']
        employee.email = request.POST['email']
        employee.phone = request.POST['phone']
        employee.department = request.POST['department']
        employee.salary = request.POST['salary']

        employee.save()
        return redirect('employee_list')

    return render(request,'employee_edit.html',{'employee':employee})

def employee_delete(request,id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect('employee_list')