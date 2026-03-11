import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from network.models import Contact, Product, NetworkNode


def create_test_data():
    # Создаем контакты
    contact1 = Contact.objects.create(
        email='factory@electronics.com',
        country='Россия',
        city='Москва',
        street='Ленина',
        house_number='10'
    )

    contact2 = Contact.objects.create(
        email='retail@electronics.com',
        country='Россия',
        city='Санкт-Петербург',
        street='Невский',
        house_number='25'
    )

    contact3 = Contact.objects.create(
        email='ip@electronics.com',
        country='Россия',
        city='Казань',
        street='Баумана',
        house_number='5'
    )

    # Создаем продукты
    product1 = Product.objects.create(
        name='Смартфон',
        model='Xiaomi Note 10',
        release_date=date(2023, 1, 15)
    )

    product2 = Product.objects.create(
        name='Ноутбук',
        model='Lenovo ThinkPad',
        release_date=date(2023, 3, 20)
    )

    product3 = Product.objects.create(
        name='Планшет',
        model='Samsung Tab S8',
        release_date=date(2023, 2, 10)
    )

    # Создаем завод (уровень 0)
    factory = NetworkNode.objects.create(
        name='Завод Электроника',
        contacts=contact1,
        debt=0
    )
    factory.products.set([product1, product2, product3])

    # Создаем розничную сеть (уровень 1, поставщик - завод)
    retail = NetworkNode.objects.create(
        name='Магазин Электроники',
        contacts=contact2,
        supplier=factory,
        debt=50000.00
    )
    retail.products.set([product1, product2])

    # Создаем ИП (уровень 2, поставщик - розничная сеть)
    ip = NetworkNode.objects.create(
        name='ИП Иванов',
        contacts=contact3,
        supplier=retail,
        debt=15000.00
    )
    ip.products.set([product1])

    print("Тестовые данные успешно созданы!")
    print(f"Создано звеньев сети: {NetworkNode.objects.count()}")
    print(f"Создано продуктов: {Product.objects.count()}")
    print(f"Создано контактов: {Contact.objects.count()}")


if __name__ == '__main__':
    create_test_data()
