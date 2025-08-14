from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
   #file = models.FileField(upload_to='product_files/', blank=True, null=True)
# Test push speed

    def __str__(self):
        return self.name


class Page(models.Model):
    slug = models.SlugField(unique=True)  # شناسه صفحه مثل about یا contact
    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        return self.title
