from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('sign/', views.sign_view, name='sign'),
    
    # Dashboard routes
    path('dashboard/', views.volunteer_dashboard, name='volunteer_dashboard'),
    path('client-dashboard/', views.client_dashboard, name='client_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-clients/', views.admin_clients, name='admin_clients'),
    path('admin-volunteers/', views.admin_volunteers, name='admin_volunteers'),
    path('admin-tasks/', views.admin_tasks, name='admin_tasks'),
    path('admin-analytics/', views.admin_analytics, name='admin_analytics'),
]
