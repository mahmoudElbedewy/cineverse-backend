from django.db import models
from django.conf import settings

# Create your models here.
class Watchlist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    imdb_id = models.CharField(max_length=50)
    poster = models.CharField(max_length=500, null=True, blank=True)
    year = models.CharField(max_length=20)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ==> {self.title}"