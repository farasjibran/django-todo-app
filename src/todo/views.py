from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from .models import Todo

# Return list todos
def todos(request):
  todos = Todo.objects.all()

  return render(request, 'todo/index.html', {'todos': todos})

# Create todo task
@require_http_methods(["POST"])
def addTodo(request):
  todo = None
  title = request.POST.get('title')

  if title:
    todo = Todo.objects.create(title=title)
    count = Todo.objects.count()
    return render(request, 'todo/partials/itemTodo.html', {'todo': todo, 'forloop': {'counter': count}})

  return render(request, 'todo/partials/itemTodo.html', {'todo': todo})

# Mark todo as done
@require_http_methods(["PUT"])
def markAsDone(request, pk):
  todo = Todo.objects.get(pk=pk)
  todo.isDone = True
  todo.save()

  counter = request.GET.get('counter')

  return render(request, 'todo/partials/itemTodo.html', {'todo': todo, 'forloop': {'counter': counter}})

# Delete todo task
@require_http_methods(["DELETE"])
def deleteTodo(request, pk):
  todo = Todo.objects.get(pk=pk)
  todo.delete()

  return HttpResponse(status=200)