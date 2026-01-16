from django.contrib import admin
from .models import Category, Product, Order, OrderItem, Cart, CartItem

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'discounted_price', 'category', 'stock', 'is_sale', 'rating')
    list_filter = ('category', 'is_sale', 'created_at')
    search_fields = ('name', 'description')
    list_editable = ('price', 'stock', 'is_sale')

class OrderItemInline(admin.StackedInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'total_amount', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('full_name', 'email', 'id')
    inlines = [OrderItemInline]

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ('total_price',)

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'session_id', 'user', 'total_items', 'subtotal', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('session_id', 'user__username')
    readonly_fields = ('subtotal', 'total_items')
    inlines = [CartItemInline]
