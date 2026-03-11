from rest_framework import serializers
from .models import NetworkNode, Contact, Product


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['id', 'email', 'country', 'city', 'street', 'house_number']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'model', 'release_date']


class NetworkNodeListSerializer(serializers.ModelSerializer):
    """Сериализатор для списка (только основные поля)"""
    contacts = ContactSerializer(read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)

    class Meta:
        model = NetworkNode
        fields = [
            'id', 'name', 'level', 'contacts',
            'supplier_name', 'debt', 'created_at'
        ]


class NetworkNodeDetailSerializer(serializers.ModelSerializer):
    """Сериализатор для детального просмотра"""
    contacts = ContactSerializer(read_only=True)
    products = ProductSerializer(many=True, read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    supplier_id = serializers.IntegerField(source='supplier.id', read_only=True)

    class Meta:
        model = NetworkNode
        fields = [
            'id', 'name', 'level', 'contacts', 'products',
            'supplier_id', 'supplier_name', 'debt', 'created_at'
        ]


class NetworkNodeCreateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания/обновления"""
    contacts = ContactSerializer()
    products = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Product.objects.all(),
        required=False
    )

    class Meta:
        model = NetworkNode
        fields = [
            'id', 'name', 'contacts', 'products',
            'supplier', 'debt'
        ]
        read_only_fields = ['level', 'created_at']
        extra_kwargs = {
            'debt': {'read_only': True}  # Запрещаем обновление задолженности через API
        }

    def create(self, validated_data):
        contacts_data = validated_data.pop('contacts')
        products = validated_data.pop('products', [])

        contacts = Contact.objects.create(**contacts_data)
        network_node = NetworkNode.objects.create(contacts=contacts, **validated_data)

        if products:
            network_node.products.set(products)

        return network_node

    def update(self, instance, validated_data):
        contacts_data = validated_data.pop('contacts', None)
        products = validated_data.pop('products', None)

        # Обновление контактов
        if contacts_data and instance.contacts:
            for attr, value in contacts_data.items():
                setattr(instance.contacts, attr, value)
            instance.contacts.save()

        # Обновление продуктов
        if products is not None:
            instance.products.set(products)

        # Обновление остальных полей
        for attr, value in validated_data.items():
            if attr != 'debt':  # Дополнительная защита от обновления debt
                setattr(instance, attr, value)

        instance.save()
        return instance
