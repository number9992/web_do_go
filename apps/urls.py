
from django.urls import path
from  .views import *

from django.http import JsonResponse


urlpatterns = [
    path('',home,name='home'),
    path('cart',cart,name='cart'),
    path('check_out/',checkOut,name='check_out'),
    path('product_detail/',product_detail, name='product_detail'),
    path('comment',comment,name='comment'),
    path('updateQuantity/',updateQuantity,name='updateQuantity'),
    path('searched/',searched,name='searched'),
    path('autocomplete/',autocomplete, name='autocomplete'),
    path('more/',more,name='more'),
    path('viewMore',view_more,name="viewMore"),
    path('viewComany/',viewComany,name='viewComany'),
    path('apply_discount/',apply_discount,name='apply_discount'),
    path('bill/',bill,name='bill'),
    path('register',Register.as_view(),name='register'),
    path('login',Login,name='login'),
    path('logout/',logout_view,name='logout'),
    path('update_item/', updateItem, name='update_item'),

]