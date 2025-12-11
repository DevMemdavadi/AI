from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

    # Create in tenant DB
    def create(self, validated_data):
        tenant = self.context.get("tenant")    # get tenant name
        return Product.objects.using(tenant).create(**validated_data)

    # Update in tenant DB
    def update(self, instance, validated_data):
        tenant = self.context.get("tenant")
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save(using=tenant)
        return instance
