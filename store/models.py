from django.db import models
from django.utils.text import slugify

class Product(models.Model):
    DIGITAL = 'digital'
    PHYSICAL = 'physical'
    KIND_CHOICES = [(DIGITAL,'Digital'), (PHYSICAL,'Physical')]

    name        = models.CharField(max_length=200)
    slug        = models.SlugField(unique=True, blank=True)
    kind        = models.CharField(max_length=10, choices=KIND_CHOICES, default=DIGITAL)
    price_cents = models.PositiveIntegerField(default=0)  # simple for now
    description = models.TextField(blank=True)
    image       = models.ImageField(upload_to='products/', blank=True, null=True)
    file        = models.FileField(upload_to='products/files/', blank=True, null=True)  # for digital
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:50]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
