from rest_framework import serializers
from .models import Product, StockProduct,Stock

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
    # настройте сериализатор для продукта


class ProductPositionSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())
    class Meta:
        model = StockProduct
        fields = ['id', 'product', 'quantity','price']
        read_only_fields = ['id']
    # настройте сериализатор для позиции продукта на складе


class StockSerializer(serializers.ModelSerializer):
    positions = ProductPositionSerializer(many=True, required=False)
    class Meta:
        model = Stock
        fields = ['id', 'address','positions']
        read_only_fields = ['id'] # '# добавьте поле positions в список полей'

    # настройте сериализатор для склада

    def create(self, validated_data):
        # достаем связанные данные для других таблиц
        positions = validated_data.pop('positions',[])

        # создаем склад по его параметрам
        stock = super().create(validated_data)
        StockProduct.objects.bulk_create([StockProduct(stock=stock, **position) for position in positions])

        # здесь вам надо заполнить связанные таблицы
        # в нашем случае: таблицу StockProduct
        # с помощью списка positions

        return stock

    def update(self, instance, validated_data):
        # достаем связанные данные для других таблиц
        positions = validated_data.pop('positions',[])

        # обновляем склад по его параметрам
        stock = super().update(instance, validated_data)
        if positions is not None:
            instance.positions.all().delete()
            StockProduct.objects.bulk_create([StockProduct(stock=stock, **position) for position in positions])

        # здесь вам надо обновить связанные таблицы
        # в нашем случае: таблицу StockProduct
        # с помощью списка positions

        return stock
