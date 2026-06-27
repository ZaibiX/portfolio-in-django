from django.db import models

# Create your models here.
class Bio(models.Model):
    name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    description = models.TextField()
    github_link = models.URLField(blank=True)
    profile_pic = models.ImageField(blank=True, null=True, upload_to='profile_pics/')

    def __str__(self):
        return self.name