from django.shortcuts import render, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm
from django.contrib.auth.forms import UserCreationForm

@login_required
def task_list(request):
    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            return redirect("task_list")

    else:
        form = TaskForm()

    
    all_tasks = Task.objects.filter(owner=request.user)

    total_tasks = all_tasks.count()
    completed_tasks = all_tasks.filter(completed=True).count()
    pending_tasks = all_tasks.filter(completed=False).count()

    status = request.GET.get("status")
    search_query = request.GET.get("q")
    if status == "completed":
        tasks = all_tasks.filter(completed=True)

    elif status == "pending":
        tasks = all_tasks.filter(completed=False)

    else:
        tasks = all_tasks
    if search_query:
        tasks = tasks.filter(
        Q(title__icontains=search_query) |
        Q(description__icontains=search_query)
    )

    return render(
        request,
        "core/task_list.html",
        {
            "tasks": tasks,
            "form": form,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
            "search_query": search_query,
        },
     )


@login_required
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id, owner=request.user)
    task.delete()
    return redirect("task_list")

@login_required
def edit_task(request, task_id):
    task = Task.objects.get(id=task_id, owner=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect("task_list")

    else:
        form = TaskForm(instance=task)

    return render(
        request,
        "core/edit_task.html",
        {"form": form, "task": task},
    )
@login_required
def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id, owner=request.user)

    task.completed = not task.completed
    task.save()

    return redirect("task_list")
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})