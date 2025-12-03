"""
URL configuration for Emp_pro project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from crm.views import CreateemployeeView,EmployeeListView,EmployeeupdateView,EmployeedeleteView,EmployeeretrieveView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add_employee/',CreateemployeeView.as_view(),name="add"),
    path('list_employee/',EmployeeListView.as_view(),name="list"),
    path('update_employee/<int:pk>',EmployeeupdateView.as_view()),
    path('delete_emp/<int:pk>',EmployeedeleteView.as_view()),
    path('details_emp/<int:pk>',EmployeeretrieveView.as_view())
] 
