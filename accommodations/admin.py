from django.contrib import admin
from .models import Region, Hotel, Address, Phone, Image

admin.site.site_header = "Backend of tourism platform"
admin.site.site_title = "Admin panel of tourism platform"
admin.site.index_title = "Tourism management"

class AddressInline(admin.TabularInline):
    model = Address
    extra = 1
    max_num = 1

class PhoneInline(admin.TabularInline):
    model = Phone
    extra = 1

class ImageInline(admin.TabularInline):
    model = Image
    extra = 4

class HotelAdmin(admin.ModelAdmin):
    inlines = [AddressInline, PhoneInline, ImageInline]

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ("region", "name", "email", "working_hours", "min_price", "price_sum", "is_cheap")
    list_filter = ("region", "name", "min_price")
    search_fields = ("region", "name", "min_price")
    list_editable = ("min_price",)
    list_per_page = 25
    save_on_top = True

    @admin.display(description="price", ordering="min_price")
    def price_sum(self, obj):
        return f"{obj.min_price:,} soms".replace(",", " ")

    @admin.display(description="Cheap hotels", boolean=True)
    def is_cheap(self, obj):
        return obj.min_price < 1_000_000

admin.site.register(Region)