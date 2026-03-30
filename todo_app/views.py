from datetime import timedelta

from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView,CreateView,UpdateView,DeleteView

from todo_app.forms import SignupForm, TaskForm
from todo_app.models import Task
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils import timezone

# Create your views here.
class TaskListView(LoginRequiredMixin,ListView):
    model = Task
    template_name = "task_list.html"
    context_object_name = "tasks"

    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user).order_by("-created_at")
        status = self.request.GET.get("status")
        query = self.request.GET.get("q")

        if status:
            queryset = queryset.filter(status=status)
        if query:
            queryset = queryset.filter(title__icontains=query)
        return queryset

class SignupView(CreateView):
    form_class = SignupForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")

class CreateTaskView(LoginRequiredMixin,CreateView):
    model = Task
    template_name = "create_task.html"
    form_class = TaskForm
    success_url = reverse_lazy("task-list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
class UpdateTaskView(LoginRequiredMixin,UpdateView):
    model = Task
    template_name = "create_task.html"
    form_class = TaskForm
    success_url = reverse_lazy("task-list")

class TaskDeleteView(LoginRequiredMixin,DeleteView):
    def get(self,request,pk):
        task = Task.objects.get(pk=pk)
        task.delete()
        return HttpResponseRedirect("/")
    
