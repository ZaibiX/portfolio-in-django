from django.db import models

# Create your models here.
class Education(models.Model):
    degree = models.CharField(max_length=250)
    institution = models.CharField(max_length=250)
    duration = models.CharField(max_length=100)  # e.g., "2023 - Present"
    description = models.TextField()

    def __str__(self):
        return f"{self.degree} at {self.institution}"