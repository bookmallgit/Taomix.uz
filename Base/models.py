from django.db import models

class Narsalar(models.Model):
    img = models.ImageField(upload_to='media/')
    narxi = models.IntegerField()
    skidkasi = models.IntegerField()
    tafsifi = models.CharField(max_length=100)
    is_cheap = models.BooleanField(default=False)
    is_bazor = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.tafsifi
