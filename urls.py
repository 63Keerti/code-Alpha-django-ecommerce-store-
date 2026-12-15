from django.urls import path
from . import views
app_name = "store"
urlpatterns = [
    path("", views.product_list, name="products"),
    path("product/<int:pk>/", views.product_detail, name="detail"),
    path("add/<int:pk>/", views.add_to_cart, name="add"),
    path("cart/", views.cart, name="cart"),
    path("cart/update/<int:pk>/", views.update_cart, name="update"),
    path("checkout/", views.checkout, name="checkout"),
    path("orders/", views.orders, name="orders"),
]
