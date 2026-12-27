from django.urls import path

from .views import SellersView, SellerProductsView

urlpatterns = [
    path('', SellersView.as_view()),
    path('products/', SellerProductsView.as_view()),
    path('products/<slug:slug>/', SellerProductsView.as_view()),
]
