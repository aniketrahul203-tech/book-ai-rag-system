from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    rating = models.FloatField(null=True, blank=True)   # ✅ MUST
    url = models.URLField()                             # ✅ MUST

    def __str__(self):
        return self.title