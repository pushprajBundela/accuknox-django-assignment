import threading
from myapp.models import Student
print("Before save")
print("Thread outside:", threading.current_thread().name)
student = Student(name="Rahul", age=22)
student.save()
print("After save")







