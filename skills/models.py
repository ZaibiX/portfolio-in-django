from django.db import models

# Create your models here.
class Skill(models.Model):
    LEVEL_CHOICES = [
        ('adv', 'Advanced'),
        ('inter', 'Intermediate'),
        ('beg', 'Beginner'),
    ]
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES, default='inter')

    def __str__(self):
        return f"{self.name} ({self.get_level_display()})"