from django.urls import path
from .views import (
    ProductListCreateView, ProductDetailUpdateDeleteView,
    CategoryListView, ReviewListCreateView
)

urlpatterns = [
    path('products/', ProductListCreateView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailUpdateDeleteView.as_view(), name='product-detail'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('products/<int:product_id>/reviews/', ReviewListCreateView.as_view(), name='product-reviews'),
]