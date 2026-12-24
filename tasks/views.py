from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Task


def index(request):
    tasks = Task.objects.all()
    done = sum(1 for t in tasks if t.done)
    return render(request, "tasks/index.html", {"tasks": tasks, "open": len(tasks) - done, "done": done})


@require_POST
def add(request):
    title = request.POST.get("title", "").strip()
    if title:
        Task.objects.create(title=title[:200])
    return redirect("index")


@require_POST
def toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.done = not task.done
    task.save(update_fields=["done"])
    return redirect("index")


@require_POST
def delete(request, pk):
    get_object_or_404(Task, pk=pk).delete()
    return redirect("index")
