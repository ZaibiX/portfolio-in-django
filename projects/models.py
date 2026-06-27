from django.db import models

# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField()
    tech_stack = models.CharField(max_length=250)  # e.g., "React · CSS"
    github_link = models.URLField()

    def __str__(self):
        return self.title