from django.db import models

# Create your models here.


class Responsible(models.Model):
    name = models.CharField(max_length=256)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Task(models.Model):
    class Priority(models.IntegerChoices):
        LOW = 1, 'Baja'
        MEDIUM = 2, 'Media'
        HIGH = 3, 'Alta'

    name = models.CharField(max_length=256)
    description = models.TextField(blank=True)
    slug = models.SlugField(max_length=256, unique=True)
    completed = models.BooleanField(default=False)
    priority = models.IntegerField(choices=Priority.choices, default=Priority.MEDIUM)
    responsible = models.ForeignKey(
        Responsible, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-priority', '-created_at']
