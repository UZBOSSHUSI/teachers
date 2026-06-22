from django.db import models
from django.contrib.auth.models import User



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()
    image = models.ImageField(upload_to='profile/')

    def __str__(self):
        return self.user.username


class Course(models.Model):
    tovar = models.CharField(max_length=200)

    def __str__(self):
        return self.tovar


class Subject(models.Model):
    tovar = models.CharField(max_length=200)

    def __str__(self):
        return self.tovar


class Student(models.Model):
    name = models.CharField(max_length=200)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    subject = models.ManyToManyField(Subject)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    LANGUAGE_CHOICES = [
        ('uz', 'O\'zbek'),
        ('ru', 'Rus'),
        ('en', 'Ingliz'),
    ]
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='teachers/')
    language = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    subject = models.CharField(max_length=200)

    def __str__(self):
        return self.name