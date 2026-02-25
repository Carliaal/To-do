from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.utils.text import slugify
from shared.utils import get_unique_slug

from .forms import AddTaskForm, EditTaskForm, ResponsibleForm
from .models import Responsible, Task

TASKS_INFO = {
    'all': {'subtitle': 'Todas las tareas', 'url': 'tasks:tasks-list', 'pill_name': 'Todas'},
    'pending': {
        'subtitle': 'Tareas pendientes',
        'url': 'tasks:tasks-pending',
        'pill_name': 'Pendientes',
    },
    'completed': {
        'subtitle': 'Tareas completadas',
        'url': 'tasks:tasks-completed',
        'pill_name': 'Completadas',
    },
}


def task_list(request):
    tasks = Task.objects.all()
    return render(
        request,
        'tasks/task/list.html',
        {'tasks': tasks, 'subtitle': TASKS_INFO['all']['subtitle'], 'tasks_info': TASKS_INFO},
    )


def task_list_completed(request):
    tasks = Task.objects.filter(completed=True)
    return render(
        request,
        'tasks/task/list.html',
        {'tasks': tasks, 'subtitle': TASKS_INFO['completed']['subtitle'], 'tasks_info': TASKS_INFO},
    )


def task_list_pending(request):
    tasks = Task.objects.filter(completed=False)
    return render(
        request,
        'tasks/task/list.html',
        {'tasks': tasks, 'subtitle': TASKS_INFO['pending']['subtitle'], 'tasks_info': TASKS_INFO},
    )


def task_detail(request, task_slug: str):
    try:
        task = Task.objects.get(slug=task_slug)
    except Task.DoesNotExist:
        return HttpResponse(f'No existe la tarea con el slug {task_slug}')
    return render(request, 'tasks/task/detail.html', {'task': task})


def add_task(request):
    if request.method == 'POST':
        if (form := AddTaskForm(request.POST)).is_valid():
            task = form.save(commit=False)
            task.slug = get_unique_slug(Task.objects.filter, slugify(task.name))
            task.save()
            return redirect('tasks:tasks-list')
    else:
        form = AddTaskForm()
    return render(request, 'tasks/task/add.html', dict(form=form, subtitle='Añadir tarea'))


def toggle_task(request, task_slug):
    try:
        task = Task.objects.get(slug=task_slug)
        task.completed = not task.completed
        task.save()
    except Task.DoesNotExist:
        pass

    return redirect('tasks:tasks-list')


def delete_task(request, task_slug):
    try:
        Task.objects.get(slug=task_slug).delete()
    except Task.DoesNotExist:
        pass
    return redirect('tasks:tasks-list')


def edit_task(request, task_slug):
    try:
        task = Task.objects.get(slug=task_slug)
        if request.method == 'POST':
            if (form := EditTaskForm(request.POST, instance=task)).is_valid():
                task_form = form.save(commit=False)
                task.name = task_form.name
                task.completed = task_form.completed
                task.description = task_form.description
                task.priority = task_form.priority
                task.responsible = task_form.responsible
                task.slug = get_unique_slug(Task.objects.filter, slugify(task_form.name))
                task.save()
                return redirect('tasks:task-detail', task_slug=task.slug)
        else:
            form = EditTaskForm(instance=task)
    except:
        return HttpResponse(f'No existe una tarea con el slug {task_slug}')
    return render(request, 'tasks/task/edit.html', dict(form=form, subtitle='Editar tarea'))


def responsible_list(request):
    responsibles = Responsible.objects.all()
    return render(request, 'tasks/responsible/list.html', {'responsibles': responsibles})


def add_responsible(request):
    if request.method == 'POST':
        form = ResponsibleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasks:responsible-list')
    else:
        form = ResponsibleForm()
    return render(
        request, 'tasks/responsible/add.html', dict(form=form, subtitle='Añadir responsable')
    )


def edit_responsible(request, responsible_id):
    try:
        responsible = Responsible.objects.get(id=responsible_id)
        if request.method == 'POST':
            form = ResponsibleForm(request.POST, instance=responsible)
            if form.is_valid():
                form.save()
                return redirect('tasks:responsible-list')
        else:
            form = ResponsibleForm(instance=responsible)
    except Responsible.DoesNotExist:
        return HttpResponse(f'No existe el responsable con id {responsible_id}')
    return render(
        request, 'tasks/responsible/edit.html', dict(form=form, subtitle='Editar responsable')
    )


def delete_responsible(request, responsible_id):
    try:
        Responsible.objects.get(id=responsible_id).delete()
    except Responsible.DoesNotExist:
        pass
    return redirect('tasks:responsible-list')
