from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='home'),  # ← این اسم 'home' رو اینجا اضافه کن
    path('products/', views.product_list, name='product_list'),
    path('about/', views.about, name='about'),  # ← این خط جدید و مهمه  
    path('contact/', views.contact, name='contact'),  # ← این خط اضافه شده
    path('', views.product_list, name='product_list'),  # صفحه لیست محصولات
    path('product/<int:pk>/', views.product_detail, name='product_detail'),  # جزئیات محصول
    path('add/', views.add_product, name='add_product'),  # افزودن محصول
    path('product/<int:pk>/edit/', views.edit_product, name='edit_product'),  # ویرایش محصول
    path('product/<int:pk>/delete/', views.delete_product, name='delete_product'),  # حذف محصول
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:product_id>/', views.update_cart, name='update_cart'),
]
