from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Student

@receiver(post_save, sender=Student)
def student_post_save(sender, instance, created, **kwargs):
    if created:
        print(f"New Student Creatred : {instance.first_name} - {instance}")
    else:
        print(f"Student updated : {instance.first_name}")