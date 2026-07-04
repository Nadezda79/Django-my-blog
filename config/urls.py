from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

from blog.views import register

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),

    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('register/', register, name='register'),
]



