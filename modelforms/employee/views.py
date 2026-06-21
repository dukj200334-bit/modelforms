from django.shortcuts import render, redirect

from employee.forms import EmployeeForm
from employee.models import Employee


# Create your views here.

def emp(request):
    """Отображает форму добавления сотрудника и обрабатывает её отправку (POST)."""
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect('/show')
            except Exception:
                pass
    else:
        form = EmployeeForm()
    return render(request, 'index.html', {'form': form})


def show(request):
    """Отображает таблицу со списком всех сотрудников."""
    employees = Employee.objects.all()
    return render(request, "show.html", {'employees': employees})


def edit(request, id):
    """Отображает форму редактирования конкретного сотрудника."""
    employee = Employee.objects.get(id=id)
    return render(request, 'edit.html', {'employee': employee})


def update(request, id):
    """Обрабатывает отправку формы редактирования и сохраняет изменения."""
    employee = Employee.objects.get(id=id)
    form = EmployeeForm(request.POST, instance=employee)
    if form.is_valid():
        form.save()
        return redirect("/show")
    return render(request, 'edit.html', {'employee': employee})


def destroy(request, id):
    """Удаляет сотрудника по id и возвращает на страницу списка."""
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect("/show")
