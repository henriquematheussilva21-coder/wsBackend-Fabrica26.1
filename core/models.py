from django.db import models

class Liga(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Time(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    liga = models.ForeignKey(Liga, on_delete=models.CASCADE, related_name='times')

    def __str__(self):
        return self.name
