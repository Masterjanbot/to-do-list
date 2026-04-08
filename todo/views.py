from django.shortcuts import render, redirect
from .models import Task

def index(request):
    tasks = Task.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            Task.objects.create(title=title)
            return redirect('index')
        error = 'Task title cannot be empty.'
        return render(request, 'index.html', {'tasks': tasks, 'error': error})

    return render(request, 'index.html', {'tasks': tasks})


def edit_task(request, id):
    task = Task.objects.get(id=id)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            task.title = title
            task.save()
            return redirect('index')
        error = 'Task title cannot be empty.'
        return render(request, 'edit.html', {'task': task, 'error': error})
    return render(request, 'edit.html', {'task': task})





def complete_task(request, id):
    task = Task.objects.get(id=id)
    task.completed = True
    task.save()
    return redirect('index')


def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('index')