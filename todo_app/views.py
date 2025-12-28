from .models import Task
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

# Create your views here.

def add_task(request):
    task = (request.POST['task_name'])
    Task.objects.create(task_name=task)
    return redirect('home')

def mark_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = True
    task.save()
    return redirect('home')

def mark_undone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = False
    task.save()
    return redirect('home')

def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.task_name = request.POST['task_name']
        task.save()
        return redirect('home')

    context = {
        'task': task
    }

    return render(request, "edit_task.html", context)


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')