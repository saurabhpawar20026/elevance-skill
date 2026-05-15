from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)

    video_id = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title