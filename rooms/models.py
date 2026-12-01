from django.db import models

# Create your models here.
class EscapeRoom(models.Model):
    DIFFICULTY_CHOICES = [
        ("Easy", "Easy"),
        ("Medium", "Medium"),
        ("Hard", "Hard"),
        
    ]

    title = models.CharField(max_length=50)
    theme = models.CharField(max_length=50, default="Mystery")
    story = models.TextField()
    difficulty = models.CharField(max_length=30, choices=DIFFICULTY_CHOICES)
    duration_minutes = models.IntegerField()
    min_players = models.IntegerField(default=2)
    max_players = models.IntegerField(default=6)
    price_per_player = models.IntegerField()
    image_url = models.CharField(max_length=250, blank=True)
    is_available = models.BooleanField(default= True)

    def __str__(self):
        return f"{self.title}: {self.theme} ({self.difficulty}"


