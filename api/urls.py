from django.urls import path
from .views import get_users, create_user, user_detail, event_list, create_event, event_detail, login, register_event, event_registrations_list, register_event, register_event_form
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('users/', get_users, name='get_users'),
    path('users/create/', create_user, name='create_user'),
    path('users/<int:pk>/', user_detail, name='user_detail'),

    path('events/', event_list, name='event_list'),
    path('events/create/', create_event, name='create_event'),
    path('events/<int:pk>/', event_detail, name='event_detail'),

    path('login/', login, name='login'),

    path('events/<int:pk>/register/', register_event, name='register_event'),
    path('events/<int:pk>/registrations/', event_registrations_list, name='event_registrations_list'),
    path('events/<int:pk>/register-form/', register_event_form, name='register_event_form')
]