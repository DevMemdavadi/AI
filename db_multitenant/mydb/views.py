from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from django.conf import settings


class CheckTenant(APIView):
    def get(self, request, tenant):
        if tenant in settings.DATABASES:
            return Response({"message": "tenant exists"})
        else:
            return Response({"message": "tenant does NOT exist"})


# ============================================
# LIST + CREATE
# Example: /shop1/products/
# ============================================
class SimpleProductListCreate(generics.ListCreateAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        tenant = self.kwargs['tenant']
        return Product.objects.using(tenant).all()

    # Pass tenant to serializer
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["tenant"] = self.kwargs["tenant"]
        return context

    def perform_create(self, serializer):
        serializer.save()    # tenant handled inside serializer


# ============================================
# RETRIEVE + UPDATE + DELETE
# Example: /shop1/products/1/
# ============================================
class SimpleProductDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        tenant = self.kwargs['tenant']
        return Product.objects.using(tenant).all()

    # Pass tenant to serializer
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["tenant"] = self.kwargs["tenant"]
        return context

    def perform_update(self, serializer):
        serializer.save()    # update handled inside serializer

    def perform_destroy(self, instance):
        tenant = self.kwargs["tenant"]
        instance.delete(using=tenant)    # correct delete
