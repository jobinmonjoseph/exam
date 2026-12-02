from django.urls import path

from .views import ProductListCreateView, RetrieveUpdateDestroyView

urlpatterns = [
    path('products/', ProductListCreateView.as_view()),
    path('products/<int:pk>/', RetrieveUpdateDestroyView.as_view()),
]