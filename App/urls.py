from django.urls import path
from .views import (
    RecipeListAPIView,
    RecipeDetailAPIView,
    CategoryListAPIView
)

urlpatterns = [
    path("categories/", CategoryListAPIView.as_view()),
    path("recipes/", RecipeListAPIView.as_view()),
    path("recipes/<int:pk>/", RecipeDetailAPIView.as_view()),
]