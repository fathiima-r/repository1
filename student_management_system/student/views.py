from django.shortcuts import render,redirect

# Create your views here.
from .models import Student,Employee
from .forms import StudentForm,EmployeeForm

def student_create(request):
    if request.method == 'POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form=StudentForm()
    return render(request,'student_form.html',{'form':form})


def student_list(request):
    students=Student.objects.all()
    return render(request,'student_list.html',{'students':students})


def employee_create(request):
    if request.method == 'POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form=EmployeeForm()
        return render(request,'employee_form.html',{'form':form})
    
def employee_list(request):
    employee=Employee.objects.all()
    return render(request,'employee_list.html',{'employee':employee})