from django.urls import path

from todo_app import views

urlpatterns = [
    path("",views.TaskListView.as_view(),name="task-list"),
    path("signup/",views.SignupView.as_view(),name="signup"),
    path("create/",views.CreateTaskView.as_view(),name="create"),
    path("update/<int:pk>/",views.UpdateTaskView.as_view(),name="update-task"),
    path("delete/<int:pk>/",views.TaskDeleteView.as_view(),name="delete-task"),
]