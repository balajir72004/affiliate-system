from django.contrib import admin
from .models import AffiliateProfile, Product, Order, Commission, ReferralClick


@admin.register(AffiliateProfile)
class AffiliateAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_approved')
    list_filter = ('is_approved',)
    search_fields = ('user__username',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
    search_fields = ('name',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('product', 'affiliate', 'total_amount', 'created_at')
    list_filter = ('affiliate',)
    search_fields = ('product__name',)


@admin.action(description="Mark selected commissions as Paid")
def mark_as_paid(modeladmin, request, queryset):
    queryset.update(status='paid')


class CommissionAdmin(admin.ModelAdmin):
    list_display = ('affiliate', 'order', 'amount', 'status')
    list_filter = ('status',)
    actions = [mark_as_paid]


admin.site.register(Commission, CommissionAdmin)


@admin.register(ReferralClick)
class ReferralClickAdmin(admin.ModelAdmin):
    list_display = ('affiliate', 'product', 'ip_address', 'timestamp')
    list_filter = ('affiliate',)