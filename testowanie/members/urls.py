from django.urls import path
from . import views

urlpatterns=[
    path('members/',views.Members, name='Members'),
    path('show_members/',views.show_members,name='show_members')
]