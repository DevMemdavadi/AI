from rest_framework import generics
from .models import Shop, Product
from .serializers import ShopSerializer, ProductSerializer


# =========================================
# SHOP CRUD (GET, POST, PUT, PATCH, DELETE)
# =========================================

# GET all shops + POST (create shop)
class ShopListCreate(generics.ListCreateAPIView):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer


# GET one shop + PUT + PATCH + DELETE
class ShopDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer
    lookup_url_kwarg = "shop_id"
    lookup_field = "id"



# =========================================
# PRODUCT CRUD (TENANT FILTER)
# GET, POST, PUT, PATCH, DELETE
# =========================================

# GET all products of a shop + POST (create product)
class ProductListCreate(generics.ListCreateAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        shop_id = self.kwargs['shop_id']
        return Product.objects.filter(shop_id=shop_id)

    def perform_create(self, serializer):
        shop_id = self.kwargs['shop_id']
        serializer.save(shop_id=shop_id)



# GET one product + PUT + PATCH + DELETE
class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProductSerializer
    lookup_field = "id"             # important
    lookup_url_kwarg = "product_id"

    def get_queryset(self):
        shop_id = self.kwargs['shop_id']
        return Product.objects.filter(shop_id=shop_id)

    # Prevent changing shop_id during update
    def perform_update(self, serializer):
        shop_id = self.kwargs['shop_id']
        serializer.save(shop_id=shop_id)
