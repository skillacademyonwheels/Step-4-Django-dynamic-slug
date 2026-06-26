from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_dashboard, name='student'),
    path("<int:course_id>", views.student_courses_id, name='courses_id'),
    path("<str:course_slug>", views.student_courses, name='courses'),
    
    # path('courses', views.student_courses, name='courses'),
    # path('profile', views.student_profile, name='profile'),
]