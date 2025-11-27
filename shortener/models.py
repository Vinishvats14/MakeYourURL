from django.db import models
from django.contrib.auth.models import User
from .utils import generate_random_code

class Link(models.Model):
    original_url = models.URLField()
    short_code = models.CharField(max_length=10, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True) # Allow null for anonymous for now or force auth

    def save(self, *args, **kwargs):
        if not self.short_code:
            new_code = generate_random_code()
            while Link.objects.filter(short_code=new_code).exists():
                new_code = generate_random_code()
            self.short_code = new_code
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.short_code} -> {self.original_url}"

class Click(models.Model):
    link = models.ForeignKey(Link, related_name='clicks', on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    def __str__(self):
        return f"Click on {self.link.short_code} at {self.timestamp}"

