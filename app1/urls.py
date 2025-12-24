
from django.urls import path
from app1.views import student_data
urlpatterns = [
    path('student/',student_data,name='student')
]
