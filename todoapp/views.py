from django.shortcuts import render, redirect, get_object_or_404
from .models import Task


def task_list(req):
    tasks = Task.objects.all().order_by("-created_at")
    return render(req, "todo/task_list.html", {"tasks": tasks})


def task_create(req):
    if req.method == "POST":
        title = req.POST.get("title")
        description = req.POST.get("description")

        if title:
            Task.objects.create(title=title, description=description)
            return redirect("todoapp:task_list")

        error = "Title cannot be empty"
        return render(req, "todo/task_form.html", {"error": error})

    return render(req, "todo/task_form.html")


def task_update(req, pk):
    task = get_object_or_404(Task, pk=pk)

    if req.method == "POST":
        title = req.POST.get("title", "").strip()
        description = req.POST.get("description", "").strip()

        if title:
            task.title = title
            task.description = description
            task.save()
            return redirect("todoapp:task_list")

        return render(req, "todo/task_form.html", {
            "task": task,
            "error": "Title cannot be empty"
        })

    return render(req, "todo/task_form.html", {"task": task})


def task_delete(req, pk):
    task = get_object_or_404(Task, pk=pk)

    if req.method == "POST":
        task.delete()
        return redirect("todoapp:task_list")

    return render(req, "todo/task_confirm_Delete.html", {"task": task})


def toggle_task_complete(req, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect("todoapp:task_list")