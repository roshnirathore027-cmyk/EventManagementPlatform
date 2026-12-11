import uuid
from django.db import models
from django.contrib.auth.models import User


class Organization(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    organization_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    logo = models.ImageField(
        upload_to='organization_logos/',
        blank=True,
        null=True
    )

    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.organization_name



class Event(models.Model):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='events'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    venue = models.CharField(max_length=255)
    banner = models.ImageField(
        upload_to='event_banners/',
        blank=True,
        null=True
    )
    capacity = models.PositiveIntegerField(default=100)

    ticket_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



class Registration(models.Model):
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='registrations'
    )

    participant_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    registration_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.participant_name} - {self.event.title}"


