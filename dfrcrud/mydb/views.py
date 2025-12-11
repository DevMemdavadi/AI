# =========================================================
# IMPORTS
# =========================================================

# FUNCTION-BASED API import
from rest_framework.decorators import api_view      # <-- FUNCTION-BASED API

# COMMON imports (used in BOTH function-based and class-based)
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

# CLASS-BASED API import
from rest_framework.views import APIView             # <-- CLASS-BASED API

# GENERIC API import
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
# <-- GENERIC API (most simple)

from rest_framework.viewsets import ModelViewSet    # <-- VIEWSET
from rest_framework.routers import DefaultRouter    # <-- ROUTER


from .models import Product
from .serializers import ProductSerializer



# =========================================================
#  FUNCTION-BASED APIs (@api_view)
# =========================================================

# ---------------------------------------------------------
# API 1 (Function-Based): LIST ALL + CREATE
# URL: /api/products/
# METHODS: GET, POST
# ---------------------------------------------------------
@api_view(['GET', 'POST'])
def product_list_create(request):
    """FUNCTION-BASED API: GET all products OR CREATE a product"""

    # -------- GET --------
    if request.method == 'GET':
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    # -------- POST --------
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Product added successfully"},
                        status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# ---------------------------------------------------------
# API 2 (Function-Based): RETRIEVE + UPDATE + PATCH + DELETE
# URL: /api/products/<pk>/
# METHODS: GET, PUT, PATCH, DELETE
# ---------------------------------------------------------
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def product_detail(request, pk):
    """FUNCTION-BASED API: Single product retrieve/update/delete"""

    # Get product or 404
    product = get_object_or_404(Product, pk=pk)

    # -------- GET (retrieve) --------
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    # -------- PUT (full update) --------
    if request.method == 'PUT':
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product updated successfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -------- PATCH (partial update) --------
    if request.method == 'PATCH':
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product partially updated"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -------- DELETE --------
    if request.method == 'DELETE':
        product.delete()
        return Response({"message": "Product deleted successfully"},
                        status=status.HTTP_204_NO_CONTENT)



# =========================================================
#  CLASS-BASED APIs (APIView)
# =========================================================

# ---------------------------------------------------------
# API 3 (Class-Based): LIST + CREATE
# URL: /api/products-class/
# METHODS: GET, POST
# ---------------------------------------------------------
class ProductList(APIView):
    """CLASS-BASED API: GET all + CREATE"""

    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product added successfully"},
                            status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# ---------------------------------------------------------
# API 4 (Class-Based): RETRIEVE + UPDATE + PATCH + DELETE
# URL: /api/products-class/<pk>/
# METHODS: GET, PUT, PATCH, DELETE
# ---------------------------------------------------------
class ProductDetail(APIView):
    """CLASS-BASED API: Single product CRUD"""

    # Helper method to get product
    def get_object(self, pk):
        return get_object_or_404(Product, pk=pk)

    # -------- GET --------
    def get(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    # -------- PUT --------
    def put(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product updated successfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -------- PATCH --------
    def patch(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product partially updated"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -------- DELETE --------
    def delete(self, request, pk):
        product = self.get_object(pk)
        product.delete()
        return Response({"message": "Product deleted successfully"},
                        status=status.HTTP_204_NO_CONTENT)



# =========================================================
#  GENERIC APIs (MOST SIMPLE)
# =========================================================

# ---------------------------------------------------------
# API 5 (Generic): LIST + CREATE
# URL: /api/products-generic/
# METHODS: GET, POST
# ---------------------------------------------------------
class ProductListGeneric(ListCreateAPIView):
    """GENERIC API: Automatically handles GET + POST"""
    queryset = Product.objects.all()           # Auto fetch
    serializer_class = ProductSerializer       # Auto JSON convert



# ---------------------------------------------------------
# API 6 (Generic): RETRIEVE + UPDATE + PATCH + DELETE
# URL: /api/products-generic/<pk>/
# METHODS: GET, PUT, PATCH, DELETE
# ---------------------------------------------------------
class ProductDetailGeneric(RetrieveUpdateDestroyAPIView):
    """GENERIC API: Auto GET + PUT + PATCH + DELETE"""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


# =========================================================
#  VIEWSET CRUD (Most powerful & shortest)
# =========================================================

# ---------------------------------------------------------
# API 7 (ViewSet): FULL CRUD
# URL: handled automatically by Router
# METHODS: GET, POST, PUT, PATCH, DELETE
# ---------------------------------------------------------
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()          # All products
    serializer_class = ProductSerializer      # Convert to/from JSON
