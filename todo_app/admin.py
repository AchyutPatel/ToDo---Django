from django.contrib import admin
from .models import Task

# Register your models here.
class TaskAdmin(admin.ModelAdmin):
    list_display = ('task_name', 'completed', 'created_at', 'updated_at')
    search_fields = ('task_name',)
    
admin.site.register(Task, TaskAdmin)