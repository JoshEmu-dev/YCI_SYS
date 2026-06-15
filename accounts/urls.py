from django.urls import path
from . import views
from .views import login_view, logout_view

urlpatterns = [
    path('', login_view, name='login'),
    path('login-as/<int:user_id>/',views.login_as_user,name='login_as_user'),
    path('logout/', logout_view, name='logout'),
]