from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('complete/<int:id>/', views.complete_task),
    path('delete/<int:id>/', views.delete_task),
    path('edit/<int:id>/', views.edit_task),
]