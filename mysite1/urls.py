"""
URL configuration for mysite1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import include, path
from django.contrib import admin

from myapp1 import views
urlpatterns = [
    path('', views.index, name='index'),
    path('add_player/', views.add_player, name='add_player'),
    path('read_player/', views.read_player, name='read_player'),
    path('update_player/', views.update_player, name='update_player'),
    path('delete_player/', views.delete_player, name='delete_player'),
] 
