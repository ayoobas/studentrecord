from django.db import models
from django.core.validators import MaxValueValidator
from django.utils.timezone import now

class Student(models.Model):
    name = models.CharField(max_length = 100, verbose_name = "student name")
    email = models.EmailField(max_length = 277, verbose_name = "email")
    address = models.CharField(max_length = 100, verbose_name = "address")
    age = models.IntegerField()
    std_class = models.CharField(max_length = 20, verbose_name = "class")
    dob = models.DateField(validators=[MaxValueValidator(limit_value=now)])
    class_teacher = models.CharField(max_length = 50, verbose_name = "teacher name")

    def __str__(self):
        return str(self.id)



