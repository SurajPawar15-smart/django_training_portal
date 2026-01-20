from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/add/', views.course_create, name='course_add'),
    path('courses/edit/<int:id>/', views.course_update, name='course_edit'),
    path('courses/delete/<int:id>/', views.course_delete, name='course_delete'),

    # Trainer URLs
    path('trainers/', views.trainer_list, name='trainer_list'),
    path('trainers/add/', views.trainer_create, name='trainer_add'),
    path('trainers/edit/<int:id>/', views.trainer_update, name='trainer_edit'),
    path('trainers/delete/<int:id>/', views.trainer_delete, name='trainer_delete'),

   
    # Student URLs
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_create, name='student_add'),
    path('students/edit/<int:id>/', views.student_update, name='student_edit'),
    path('students/delete/<int:id>/', views.student_delete, name='student_delete'),

]