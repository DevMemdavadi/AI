from django.contrib import admin
from django.urls import path
from mydb.views import (
    ShopListCreate,
    ShopDetail,
    ProductListCreate,
    ProductDetail
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # SHOP CRUD
    path('shops/', ShopListCreate.as_view()),                        # GET, POST
    path('shops/<int:shop_id>/', ShopDetail.as_view()),              # GET, PUT, PATCH, DELETE

    # PRODUCT CRUD (tenant based)
    path('shops/<int:shop_id>/products/', ProductListCreate.as_view()),          # GET, POST
    path('shops/<int:shop_id>/products/<int:product_id>/', ProductDetail.as_view()),  # GET, PUT, PATCH, DELETE
]
