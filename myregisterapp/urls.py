from django.urls import path
from . import views

app_name = 'myregisterapp'

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('signin/', views.signin_view, name='signin'),
    path('logout/', views.logout_view, name='logout'),
]