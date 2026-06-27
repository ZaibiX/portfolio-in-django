from django.db import models

# Create your models here.
class ContactInfo(models.Model):
    email = models.EmailField()
    github_link = models.URLField()

    def __str__(self):
        return self.email

    class Meta:
        verbose_name_plural = "Contact Info"