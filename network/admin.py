from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import NetworkNode, Contact, Product


class ContactInline(admin.StackedInline):
    model = Contact
    can_delete = False


class ProductInline(admin.TabularInline):
    model = NetworkNode.products.through
    extra = 1
    verbose_name = 'Продукт'
    verbose_name_plural = 'Продукты'


@admin.action(description='Очистить задолженность перед поставщиком')
def clear_debt(modeladmin, request, queryset):
    updated = queryset.update(debt=0)
    modeladmin.message_user(
        request,
        f'Задолженность очищена у {updated} объектов'
    )


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'supplier_link', 'get_city', 'debt', 'created_at']
    list_filter = ['level', 'contacts__city']
    search_fields = ['name', 'contacts__city', 'contacts__country']
    actions = [clear_debt]
    inlines = [ProductInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'level', 'supplier')
        }),
        ('Финансовая информация', {
            'fields': ('debt',),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ['level', 'created_at']

    def supplier_link(self, obj):
        if obj.supplier:
            url = reverse('admin:network_networknode_change', args=[obj.supplier.id])
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "-"

    supplier_link.short_description = 'Поставщик'

    def get_city(self, obj):
        return obj.contacts.city if hasattr(obj, 'contacts') and obj.contacts else "-"

    get_city.short_description = 'Город'
    get_city.admin_order_field = 'contacts__city'

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('contacts', 'supplier')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['email', 'country', 'city', 'street', 'house_number']
    list_filter = ['country', 'city']
    search_fields = ['email', 'country', 'city']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'model', 'release_date']
    list_filter = ['release_date']
    search_fields = ['name', 'model']
