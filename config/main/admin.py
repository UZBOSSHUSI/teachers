from django.contrib import admin
from .models import Profile, Course, Subject, Student, Teacher

admin.site.register(Profile)
admin.site.register(Course)
admin.site.register(Subject)
admin.site.register(Student)
admin.site.register(Teacher)