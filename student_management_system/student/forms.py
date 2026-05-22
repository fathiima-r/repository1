from django import forms
from  .models import Student,Employee


class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        # fields="__all__"
        fields=["name","email","course"]

class EmployeeForm(forms.ModelForm):
    class Meta:
        model=Employee
        fields=["name","age","phone","email","experience","department"]
