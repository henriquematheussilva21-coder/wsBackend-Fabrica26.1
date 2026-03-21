from django.urls import path
from . import views

urlpatterns = [
    path('ligas/', views.liga_list, name='liga_list'),
    path('times/', views.time_list, name='time_list'),
    path('times/novo/', views.time_create, name='time_create'),
    path('times/<int:pk>/', views.team_detail, name='team_detail'),
    path('times/<int:pk>/editar/', views.time_edit, name='time_edit'),
    path('times/<int:pk>/deletar/', views.time_delete, name='time_delete'),
]