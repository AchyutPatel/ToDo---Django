from django.shortcuts import render
from todo_app.models import Task

def home(request):
    tasks = Task.objects.filter(completed=False).order_by('-created_at')
    # print(tasks)
    completed_tasks = Task.objects.filter(completed=True).order_by('-updated_at')
    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks
    }
    return render(request, 'home.html', context)

