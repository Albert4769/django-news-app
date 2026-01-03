from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    url = models.URLField()
    source = models.CharField(max_length=100)
    published_at = models.DateTimeField()

    def __str__(self):
        return self.title

