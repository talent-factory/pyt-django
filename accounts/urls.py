from django.urls import path
from . import views
from .views import UserListView

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('users/', UserListView.as_view(), name='list-user'),
]
