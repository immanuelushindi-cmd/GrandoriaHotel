from django.db import models


class Room(models.Model):
    ROOM_TYPES = [
        ('standard', 'Standard'),
        ('deluxe', 'Deluxe'),
        ('suite', 'Suite'),
        ('presidential', 'Presidential'),
        ('family', 'Family'),
        ('executive', 'Executive'),
    ]

    VIEW_TYPES = [
        ('ocean', 'Ocean View'),
        ('city', 'City View'),
        ('garden', 'Garden View'),
        ('pool', 'Pool View'),
        ('mountain', 'Mountain View'),
    ]

    name = models.CharField(max_length=150)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    view_type = models.CharField(max_length=20, choices=VIEW_TYPES, blank=True)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    capacity = models.PositiveIntegerField(default=2, help_text="Max number of guests")
    size_sqft = models.PositiveIntegerField(default=0, help_text="Room size in sq ft")
    description = models.TextField()
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} (${self.price_per_night}/night)"

    class Meta:
        ordering = ['price_per_night']


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]

    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    guest_name = models.CharField(max_length=150)
    guest_email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    check_in = models.DateField()
    check_out = models.DateField()
    guest_count = models.PositiveIntegerField(default=1)
    special_requests = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.guest_name} — {self.room.name} ({self.check_in} to {self.check_out})"

    class Meta:
        ordering = ['-created_at']


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.subject}"

    class Meta:
        ordering = ['-created_at']