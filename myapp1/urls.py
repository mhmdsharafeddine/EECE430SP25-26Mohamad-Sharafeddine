# path name to the ‘index’ function in ‘views.py’
from django.urls import include, path
from . import views

urlpatterns = [
    path('', include('myapp1.urls')),
]