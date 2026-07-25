from django.urls import path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('connexion/', views.LoginComingSoonView.as_view(), name='login'),
    path('inscription/', views.RegisterComingSoonView.as_view(), name='register'),
]
