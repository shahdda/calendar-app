from django.urls import path
from . import views

urlpatterns = [
    path('', views.calendar_home, name='calendar_home'),
    path('events/', views.event_list, name='event_list'),
    path('add/', views.add_event, name='add_event'),
    path('event/<int:event_id>/', views.event_detail, name='event_detail'),
    path('event/<int:event_id>/edit/', views.edit_event, name='edit_event'),
    path('event/<int:event_id>/delete/', views.delete_event, name='delete_event'),
    path('upcoming/', views.upcoming_events, name='upcoming_events'),
]
