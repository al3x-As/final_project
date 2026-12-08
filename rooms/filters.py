import django_filters
from . models import EscapeRoom

class RoomFilter(django_filters.FilterSet):

    order_by = django_filters.OrderingFilter(
        label='Sort by',
        empty_label='Default',
        fields=(
            ('price_per_player', 'price'),
            ('duration_minutes', 'duration'),
        ),
        choices=[
            ('price', 'Price: Low to High'),
            ('-price', 'Price: High to Low'),
            ('duration', 'Duration: Shortest First'),
            ('-duration', 'Duration: Longest First'),
        ]
    )

    class Meta:
        model = EscapeRoom
        fields = {
            'theme': ['exact'],
            'difficulty': ['exact'],
        }