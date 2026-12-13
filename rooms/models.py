from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class EscapeRoom(models.Model): #create a model for all the information of a room
    DIFFICULTY_CHOICES = [
        ("Easy", "Easy"),
        ("Medium", "Medium"),
        ("Hard", "Hard"),
        
    ]

    THEME_CHOICES = [
        ('Horror', 'Horror'),
        ('Mystery', 'Mystery'),
        ('Sci-Fi', 'Sci-Fi'),
        ('Adventure', 'Adventure'),
        ('Historical', 'Historical'),
    ]

    title = models.CharField(max_length=50)
    theme = models.CharField(max_length=50, choices=THEME_CHOICES)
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


class Review(models.Model): #create a model for all the information of a review
    RATING_CHOICES = [
        (5, '5 - Amazing'),
        (4, '4 - Great'),
        (3, '3 - Good'),
        (2, '2 - Fair'),
        (1, '1 - Poor'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
    room = models.ForeignKey(EscapeRoom, on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField(choices=RATING_CHOICES, default=5)
    comment = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.room} ({self.rating}/5)"