import uuid

from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import User ,AbstractUser ,Group ,Permission
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
# Create your models here.

# class User_profile(AbstractUser):
#     age = models.IntegerField(default=0,null=True,blank=True)
#     sex_choice =((0, 'nữ'),(1,'nam'))
#     sex =models.IntegerField(choices=sex_choice,default=0,null=True,blank=True)
#     address = models.CharField(max_length=120,default="",null=True,blank=True)
#     phone = models.IntegerField(null=True,blank=True)
#     # relate_to để đặt tên cho các mối quan hệ
#     groups = models.ManyToManyField(Group, blank=True, related_name='custom_user_groups')
#     user_permissions = models.ManyToManyField(Permission, blank=True, related_name='custom_user_permissions')
#     #  permission là quyền user của người dun

class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']
        labels = {
            'first_name': 'Họ',
            'last_name': 'Tên',
            'email': 'Email của bạn',
            'username': 'Tên đăng nhập',
            'password1': 'Mật khẩu',
            'password2': 'Xác nhận mật khẩu',
        }

    def __init__(self, *args, **kwargs):
        super(CreateUserForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-input'})  # để dùng với CSS đã viết


class Category(models.Model):
    sub_category = models.ForeignKey('self', on_delete=models.CASCADE, related_name='sub_categories', null=True,
                                     blank=True)

    name = models.CharField(max_length=120, default="", null=True, blank=True)
    slug = models.SlugField(max_length=128, unique=True)
    describe = models.CharField(max_length=120, default="", null=True, blank=True)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

    def is_sub_category(self):
        return self.sub_category is not None

class More(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category_more')
    hardness = models.FloatField(default=0, null=True, blank=True)
    average_weight = models.FloatField(default=0, null=True, blank=True)
    describe_more = models.CharField(max_length=200, default="loại đá đẹp phong thủy tốt ")
    image = models.ImageField(null=True, blank=True)

    def __str__(self):
        return self.category.name

    @property
    def ImageURL(self):
        try:
            url = self.image.url
        except:
            url = ''
        return url


class MoreImage(models.Model):
    more = models.ForeignKey(More, on_delete=models.CASCADE, related_name="product_images")
    image = models.ImageField(null=True,blank=True,upload_to="product_images/")

    def __str__(self):
        return f"Image for {self.more.category.name}"


class Beauty(models.Model):
    more = models.ForeignKey(More, on_delete=models.CASCADE, related_name='beauty_set')  # giả sử More có ID = 1
    beauty_name = models.CharField(max_length=50, default="màu sắc trong suốt")
    beauty_describe = models.CharField(max_length=200, default="độ tinh khiết tuyệt đối mang lại vẻ đẹp thiên nhiên cho người dùng")

    def __str__(self):
        return self.beauty_name

class Spiritual(models.Model):
    more = models.ForeignKey(More, on_delete=models.CASCADE, related_name='spiritual_set')  # giả sử More có ID = 1
    spipritual_name = models.CharField(max_length=50, default="chất át tà khí")
    spiritual_describe = models.CharField(max_length=200, default="giúp vận khí ngôi nhà tốt hơn gia chủ phát tài lộc miên mãn hơn")

    def __str__(self):
        return self.spipritual_name



class Brand(models.Model):
    name = models.CharField(max_length=120,default="",null=True,blank=True)
    describe =models.CharField(max_length=120,default="",null=True,blank=True)
    image = models.ImageField(null=True,blank=True)

    def __str__(self):
        return self.name




class Product(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products')
    brand = models.ForeignKey(Brand,on_delete=models.CASCADE,related_name='products_brand',null=True,blank=True)
    name = models.CharField(max_length=120,default="",null=True,blank=True)
    price = models.IntegerField(default=0,null=True)
    image = models.ImageField(null=True,blank=True)
    view = models.IntegerField(default=0,null=True,blank=True)
    sale_price = models.IntegerField(default = 0,null=True,blank=True)
    decribe = models.CharField(max_length=120,default="",null=True,blank=True)
    weight = models.FloatField(default=0,null=True,blank=True)
    guarantee = models.IntegerField(default=12,null=True,blank=True)
    origin = models.CharField(default="việt nam ",null=True,blank=True)


    def average_rating(self):
        reviews = self.customerreview_set.filter(is_verified=True)
        avg = reviews.aggregate(models.Avg('rating_star'))['rating_star__avg']
        return round(avg, 1) if avg else 0

    def rating_distribution(self):
        return {
            i: self.customerreview_set.filter(rating_star=i).count()
            for i in range(1, 6)
        }

    def save(self, *args, **kwargs):
        if self.sale_price and self.price and self.sale_price >= self.price:
            raise ValidationError("Giá khuyến mãi phải nhỏ hơn giá gốc.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    @property
    def ImageURL(self):
        try:
            url = self.image.url
        except:
            url =''
        return url
    @property
    def get_price(self):
        total_price = self.price -self.sale_price

        return total_price



class CustomerReview(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews', null=True, blank=True)
    rating_star = models.IntegerField(choices=[(i, f"{i} sao") for i in range(1, 6)])
    comment = models.TextField()
    is_verified = models.BooleanField(default=False)
    review_date = models.DateTimeField(auto_now_add=True)
    helpful_votes = models.PositiveIntegerField(default=0)
    not_helpful_votes = models.PositiveIntegerField(default=0)

    datetime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - {self.rating_star} sao"


class ProductImage(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='images')
    image = models.ImageField(null=True,blank=True,upload_to="product_images/")

    def __str__(self):
        return f"Image for {self.product.name}"



class DiscountCode(models.Model):
    code = models.CharField(max_length=120,default="",null=True,blank=True,unique=True)
    description = models.CharField(max_length=120,default="",null=True,blank=True)
    discount_percent = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created_at =models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True,blank=True)
    def __str__(self):
        return f"{self.code} - {self.discount_percent}%"




class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)

    date_order = models.DateTimeField(auto_now_add=True)
    complete = models.BooleanField(default=False)
    transaction_id = models.CharField(max_length=128,default="",null=True,blank=True)
    discount_code = models.ForeignKey(DiscountCode, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return str(self.id)

    @property

    def get_cart_items(self):
        oderitems =  self.oderitem_set.all()
        total = sum([item.quantity for item in oderitems])
        return  total

    def get_cart_total(self):
        orderitems = self.oderitem_set.all()
        total = sum([item.get_total for item in orderitems] )
        return total
class OderItem(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='items')
    order = models.ForeignKey(Order,on_delete=models.CASCADE,null=True,blank=True)
    quantity = models.IntegerField(default=0)
    date_added = models.DateTimeField(auto_now_add=True)

    @property

    def get_total(self):
        total = self.quantity * self.product.price
        return total






class ShippingAddress(models.Model):
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, blank=True, null=True)
    full_name =models.CharField(default="",max_length=200)
    address = models.CharField(max_length=200,null=True)
    city = models.CharField(max_length=200,null=True)
    state= models.CharField(max_length=200,null=True)
    mobile = models.CharField(max_length=200,null=True)
    date_added = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.address

