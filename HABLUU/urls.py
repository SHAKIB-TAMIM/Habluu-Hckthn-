from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.dashboard, name='dashboard'), 
    #path('', views.home, name='home'),
    path('save_cgpa/', views.save_cgpa, name='save_cgpa'),
    path('skill/', views.skill, name='skill'),
    path('dress/', views.dress, name='dress'),
    path('job_search/', views.job_search, name='job_search'),
    path('run/', views.run, name='run'),
    path('gym/', views.gym, name='gym'),
    path('get_marathon_data/', views.get_marathon_data, name='get_marathon_data'),  # Add this new route
    path('get_nearby_gyms/', views.get_nearby_gyms, name='get_nearby_gyms'),  # URL for fetching gyms data
    path('get_nearby_gymbros/', views.get_nearby_gymbros, name='get_nearby_gymbros'),  # URL for fetching gymbros data
    path('movie/', views.movie_view, name='movie'),
    path('fakibaj/', views.fakibaj, name='fakibaj'),
    path('fun/', views.fun , name='fun'),
    path('update-tip-status/', views.update_tip_status, name='update_tip_status'),
    path('mood/', views.mood_tracker, name='mood_tracker'),
    path('modeai/', views.mood_ai_page, name='modeai_page'),
    path('mood/history/', views.mood_history, name='mood_history'),
    path('mood/process/', views.process_mood_message, name='process_mood_message'),
    path('wellness/', views.wellness_companion, name='wellness_companion'),
]
    
