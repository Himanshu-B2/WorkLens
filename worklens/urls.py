from django.contrib import admin
from django.urls import path
from portal import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('officer/', views.officer_dashboard, name='officer_dashboard'),
    path('work/<int:pk>/', views.work_detail, name='work_detail'),
    path('work/create/', views.create_work, name='create_work'),
]
