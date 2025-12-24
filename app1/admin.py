from django.contrib import admin
from app1.models import Student_registration
# Register your models here.

@admin.register(Student_registration)
class admin_students(admin.ModelAdmin):
    list_display=['Name','Email','Mobile','Gender','Course','Address']
    