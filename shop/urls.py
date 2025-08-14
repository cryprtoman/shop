from django.urls import path
from .views import (
    home, about, contact, product_list, product_detail,
    add_product, edit_product, delete_product,
    add_to_cart, remove_from_cart, update_cart, cart_detail,
    register_view, login_view, logout_view, dashboard_view,
    page_detail
)

urlpatterns = [
    path('', home, name='home'),  # صفحه اصلی
    path('products/', product_list, name='product_list'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('add-product/', add_product, name='add_product'),
    path('edit-product/<int:pk>/', edit_product, name='edit_product'),
    path('delete-product/<int:pk>/', delete_product, name='delete_product'),

    # سبد خرید
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:product_id>/', update_cart, name='update_cart'),

    # صفحات عمومی
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('page/<slug:slug>/', page_detail, name='page_detail'),

    # کاربر و ادمین
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),
]
