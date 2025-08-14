from django.contrib import admin
from .models import Product, Page

# مدیریت محصولات
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'image']
    search_fields = ['name']  # اضافه کردن جستجو روی نام محصول
    list_filter = ['price']   # فیلتر قیمت (اختیاری)

# مدیریت صفحات محتوا
@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}
