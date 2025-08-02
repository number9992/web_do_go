from django.contrib import admin
from .models import *
# Register your models here.


admin.site.register(Category)
admin.site.register(CustomerReview)
admin.site.register(Beauty)
admin.site.register(Spiritual)
admin.site.register(MoreImage)
admin.site.register(Brand)
admin.site.register(Order)
admin.site.register(OderItem)
admin.site.register(ProductImage)
admin.site.register(DiscountCode)
admin.site.register(ShippingAddress)

class ProductImageInline(admin.TabularInline):  # hoặc admin.StackedInline nếu bạn muốn hiển thị theo chiều dọc
    model = ProductImage
    extra = 3  # số form trống để thêm ảnh mới
    max_num = 10  # tùy chọn: giới hạn số ảnh

# Gắn Inline vào Product
class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline]

# Đăng ký model với admin
admin.site.register(Product, ProductAdmin)


class BeautyInline(admin.TabularInline):
    model =Beauty
    extra = 3  # số form trống để thêm ảnh mới
    max_num = 3

class SpiritualInline(admin.TabularInline):
    model = Spiritual
    extra = 3  # số form trống để thêm ảnh mới
    max_num = 3

class MoreImageInline(admin.TabularInline):  # hoặc admin.StackedInline nếu bạn muốn hiển thị theo chiều dọc
    model = MoreImage
    extra = 3  # số form trống để thêm ảnh mới
    max_num = 3  # tùy chọn: giới hạn số ảnh
class MoreAdmin(admin.ModelAdmin):
    inlines = [BeautyInline,SpiritualInline,MoreImageInline]
admin.site.register(More, MoreAdmin)
