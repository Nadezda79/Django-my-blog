from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),

    path('create/', views.post_create, name='post_create'),

    path('post/<int:pk>/', views.post_detail, name='post_detail'),

    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),

    path('post/<int:pk>/delete/', views.post_delete, name='post_delete'),

    path('post/<int:pk>/comment/', views.add_comment, name='add_comment'),

    path('register/', views.register, name='register'),

    path('logout/', views.logout_view, name='logout'),


    path(
         'login/',
         auth_views.LoginView.as_view(template_name='login.html'),
          name='login'),
]
