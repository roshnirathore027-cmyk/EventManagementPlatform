
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('create-event/', views.create_event_view, name='create_event'),
    path('edit-event/<int:event_id>/', views.edit_event_view, name='edit_event'),
    path('delete-event/<int:event_id>/', views.delete_event_view, name='delete_event'),

    path('public-events/', views.public_events_view, name='public_events'),
    path('event/<int:event_id>/', views.public_event_detail_view, name='public_event_detail'),

    path('event/<int:event_id>/participants/', views.participants_view, name='participants'),
    path('event/<int:event_id>/export/', views.export_participants_csv, name='export_csv'),
]
