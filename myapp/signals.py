from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Student
import threading
@receiver(post_save, sender=Student)
def student_saved(sender, instance, created, **kwargs):
    print("Signal executed!")
    print("Thread name inside signal:", threading.current_thread().name)
    print("New student created:" if created else "Student updated:", instance.name)
