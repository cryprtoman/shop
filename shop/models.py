from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)  # 👈 جدید

    def __str__(self):
        return self.name
