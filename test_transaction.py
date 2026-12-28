from django.db import transaction
from myapp.models import Student
try:
    with transaction.atomic():
        Student.objects.create(name="Amit", age=23)
        print("Student saved!")
        raise Exception("Something went wrong")
except Exception as e:
    print("Error:", e)
print("Total students:", Student.objects.filter(name="Amit").count())
