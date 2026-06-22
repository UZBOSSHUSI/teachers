import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from main.models import Teacher

def create_sample_teachers():
    # Clear existing teachers to avoid duplicates for this demo
    Teacher.objects.all().delete()
    
    teachers_data = [
        {'name': 'Jasur Akramov', 'language': 'uz', 'subject': 'Matematika'},
        {'name': 'Shahlo Karimova', 'language': 'uz', 'subject': 'O\'zbek tili'},
        {'name': 'Dmitry Ivanov', 'language': 'ru', 'subject': 'Fizika'},
        {'name': 'Elena Sidorova', 'language': 'ru', 'subject': 'Rus tili'},
        {'name': 'John Smith', 'language': 'en', 'subject': 'English Literature'},
        {'name': 'Sarah Connor', 'language': 'en', 'subject': 'IELTS Preparation'},
    ]

    for data in teachers_data:
        Teacher.objects.get_or_create(**data)
    
    print("Sample teachers created successfully!")

if __name__ == "__main__":
    create_sample_teachers()
