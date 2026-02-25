from django.urls import path

from tasks import views

app_name = 'tasks'

urlpatterns = [
    path('', views.task_list, name='tasks-list'),
    path('completed/', views.task_list_completed, name='tasks-completed'),
    path('pending/', views.task_list_pending, name='tasks-pending'),
    path('add/', views.add_task, name='task-add'),
    path('responsibles/', views.responsible_list, name='responsible-list'),
    path('responsibles/add/', views.add_responsible, name='responsible-add'),
    path(
        'responsibles/<int:responsible_id>/edit/', views.edit_responsible, name='responsible-edit'
    ),
    path(
        'responsibles/<int:responsible_id>/delete/',
        views.delete_responsible,
        name='responsible-delete',
    ),
    path('<slug:task_slug>/toggle/', views.toggle_task, name='task-toggle'),
    path('<slug:task_slug>/delete/', views.delete_task, name='task-delete'),
    path('<slug:task_slug>/edit/', views.edit_task, name='task-edit'),
    path('<slug:task_slug>/', views.task_detail, name='task-detail'),
]
