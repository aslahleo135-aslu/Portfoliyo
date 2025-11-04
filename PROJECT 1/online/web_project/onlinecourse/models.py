from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)  

    def __str__(self):
        return f"{self.name} by {self.instructor}"

