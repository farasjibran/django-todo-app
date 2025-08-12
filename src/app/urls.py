from django.contrib import admin
from django.urls import path

from todo.views import todos, addTodo, markAsDone, deleteTodo

urlpatterns = [
    # Routes Todos
    path('', todos, name='todos'),
    path('add-todo/', addTodo, name='addTodo'),
    path('mark-as-done/<int:pk>/', markAsDone, name='markAsDone'),
    path('delete-todo/<int:pk>/', deleteTodo, name='deleteTodo'),

    # Admin Routes
    path('admin/', admin.site.urls),
]
