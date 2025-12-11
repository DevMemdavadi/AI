from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import ProductList, ProductDetail

# ---------------------------------------------------------
# ROUTER (automated URLs for ViewSet)
# ---------------------------------------------------------
router = DefaultRouter()
router.register('products-viewset', views.ProductViewSet, basename='products-viewset')


urlpatterns = [

    # FUNCTION-BASED URLs
    path('products/', views.product_list_create),
    path('products/<int:pk>/', views.product_detail),

    # CLASS-BASED URLS (APIView)
    path('products-class/', ProductList.as_view()),
    path('products-class/<int:pk>/', ProductDetail.as_view()),

    # GENERIC URLS
    path('products-generic/', views.ProductListGeneric.as_view()),
    path('products-generic/<int:pk>/', views.ProductDetailGeneric.as_view()),

    # VIEWSET URLS (AUTO GENERATED)
    path('', include(router.urls)),
]
