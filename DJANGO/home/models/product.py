from django.db import models
from ckeditor.fields import RichTextField

class ProductCategory(models.Model):
    """Product category table"""
    name = models.CharField(max_length=255, unique=True, verbose_name="Category name")
    description = models.TextField(blank=True, null=True, verbose_name="Category description")
    thumbnail = models.ImageField(upload_to='static/uploaded/category_thumbnails/',
                                     blank=True, null=True, verbose_name='Thumbnail')
    is_active = models.BooleanField(default=True, verbose_name="Active")
    created_at = models.DateTimeField(auto_now=True, verbose_name="Created at")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated at")

    class Meta:
        verbose_name = "product category"
        verbose_name_plural = "Product categories"

    def __str__(self):
        return self.name