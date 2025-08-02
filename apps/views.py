from datetime import timezone
from itertools import product

from django.contrib.auth import authenticate, login
from django.contrib.gis.geometry import json_regex
from django.db.backends.dummy.base import complain
from django.http import HttpResponse,JsonResponse
from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from pyexpat.errors import messages
from unicodedata import category
from django.db import models
from .forms import *
from django.views import View
from .models import *
from .models import OderItem
from  django.core.paginator import Paginator
from django.utils import timezone
# paginator là một thư viện  để chia nhỏ danh sách dữ liệu từng trang một
# Create your views here.

# def home(request):
#     products = Product.objects.all()
#     #  LẤY TẤT CẢ CÁC SẢN PHẨM RA
#     paginator = Paginator(products,3)
#     #  tạo một đối tượng phân trang paginator
#     # Paginator(products,10) là chia tất cả các sản phẩm một trang có 10 sản phẩm
#
#     page_number = request.GET.get('page',1)
#     #  - request.GET: là một dictionary đặc biệt chứa các tham số người dùng gửi qua URL bằng phương thức GET.
#     # - .get('page'): dùng để lấy giá trị của tham số page, nếu có.
#     #  tóm lại là get('page') để lấy giá trị tham số ?{{}}
#     # nếu k nhấn mặc định là trang đầu tiên
#     #  để lấy số trang người dùng ấn
#     page_obj = paginator.get_page(page_number)
#     # gán biến chứa vị trí các trang  page_obj
#     # get_page(2): lấy vị các sản phẩm trang số 2
#     # page_obj còn có các thuộc tính khác để hỗ trợk  bên tempplate:
#     # has_previous : có trang trước k
#     # has_next : có trang sauu k
#     # number : số trang hiện tại
#     #  paginator.page.range : mảng số các trang : hiển thị tổng số trang
#
#     categories = Category.objects.filter(sub_category__isnull=False)
#     context ={'products':products,'page_obj':page_obj,'categories':categories}
#
#     return render(request, 'apps/list_products.html',context)
#
#
#
#
# def category_view(request):
#     active_category = request.GET.get('category', '')
#     # sẽ lấy dúng cái phần category đó kết hợp với số trang là ra số trang của loại cần tìm
#
#     categories = Category.objects.filter(sub_category__isnull=False)
#
#     if active_category == 'all':
#         products = Product.objects.all()
#
#
#
#     products = Product.objects.filter(category__name=active_category)
#     paginator = Paginator(products, 3)
#     page_number = request.GET.get('page',1)
#     page_obj = paginator.get_page(page_number)
#     if request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         html = render_to_string('apps/product_list.html', {'page_obj': page_obj ,})
#         return HttpResponse(html)
#
#     context = {'products': products, 'categories': categories,'page_obj':page_obj,'active_category':active_category}
#     return render(request, 'apps/list_products.html', context)
from django.db.models import F
class Register(View):
    def get(self, request):
        form = CreateUserForm()
        products = Product.objects.all()
        categories = Category.objects.filter(sub_category__isnull=False)
        return render(request, 'apps/register.html', {
            'form': form,
            'products': products,
            'categories': categories
        })

    def post(self, request):
        form = CreateUserForm(request.POST)
        products = Product.objects.all()
        categories = Category.objects.filter(sub_category__isnull=False)

        if form.is_valid():
            form.save()
            messages.success(request, "Đăng ký thành công! Vui lòng đăng nhập.")
            return redirect('login')
        else:
            # Hiển thị thông báo lỗi cụ thể
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{form.fields[field].label}: {error}")

        return render(request, 'apps/register.html', {
            'form': form,
            'products': products,
            'categories': categories
        })


    def get(self,request):
        form = CreateUserForm()
        products = Product.objects.all()
        categories = Category.objects.filter(sub_category__isnull=False)
        return render(request,'apps/register.html',{'form':form,'products':products,'categories':categories})

    def post(self, request):
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        products = Product.objects.all()
        categories = Category.objects.filter(sub_category__isnull=False)
        return render(request, 'apps/register.html', {
            'form': form,
            'products': products,
            'categories': categories
        })


        return render(request,'apps/register.html',{'form':form})
def Login(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user =  authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            messages.info(request, 'tài khoản mật khẩu không đúng')
        products = Product.objects.all()
        categories = Category.objects.filter(sub_category__isnull=False)
        context = {'products': products, 'categories': categories}
        return render(request, 'apps/login.html', context)


    return render(request,'apps/login.html')
from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('home')

def home(request):
    if request.user.is_authenticated:
        customer = request.user
        order, created = Order.objects.get_or_create(user=customer, complete=False)

    else:
        order = {'get_cart_items': 0, 'get_cart_total': 0}
    categories_parent  = Category.objects.filter(sub_category__isnull=True)
    active_category = request.GET.get('category', 'all')
    #  mặc định trang sẽ lấy giữ liệu là all nêus có gửi
    categories = Category.objects.filter(sub_category__isnull=False)
    if active_category == 'all':
        products = Product.objects.all()
    else:
        products = Product.objects.filter(category__name=active_category)

    paginator = Paginator(products, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    hot_products = Product.objects.filter(sale_price__gt=F('price')*30/100)
    more = More.objects.all()

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'active_category': active_category,
        'order':order,
        'hot_products':hot_products,
        'more':more,
        'categories_parent':categories_parent,
    }

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        html = render_to_string('apps/list_products.html', context)
        return HttpResponse(html)
    #  - Nếu điều kiện đúng, ta biết người dùng đang yêu cầu cập nhật phần sản phẩm mà không reload trang.
    # đoạn này chỉ trả về chuỗi sản phầm to string để làm mới phần sản phẩm k làm reload lại trang web


    return render(request, 'apps/home.html', context)


def get_cart_total(request, cart_item):
    total = cart_item
    discount_data = request.session.get('discount')

    if discount_data:
        try:
            discount_percent = int(discount_data.get('percent', 0))
            total *= (100 - discount_percent) / 100
        except (ValueError, TypeError):
            pass  # tránh lỗi nếu dữ liệu không hợp lệ

    return round(total, 2)

from django.shortcuts import render
from .models import Order, Product

def cart(request):
    # Kiểm tra nếu người dùng đã đăng nhập
    if request.user.is_authenticated:
        customer = request.user
        order, _ = Order.objects.get_or_create(user=customer, complete=False)
        items = order.oderitem_set.all()  # ✅ sửa lỗi gõ "oderitem" -> "orderitem"
        cartItem = order.get_cart_items
        cart_total = get_cart_total(request, order.get_cart_total())
    else:
        # Người dùng chưa đăng nhập, tạo dữ liệu giỏ hàng mặc định
        items = []  # ✅ cần khai báo rỗng để không bị lỗi khi render
        order = {'get_cart_items': 0, 'get_cart_total': 0}
        cartItem = order['get_cart_items']
        cart_total = get_cart_total(request, order['get_cart_total'])

    # Lấy thông tin khuyến mãi nếu có
    discount_info = request.session.get('discount') or {}

    context = {
        'items': items,
        'cartItem': cartItem,
        'order': order,
        'products': Product.objects.all()[:5],
        'cart_total': cart_total,
        'discount_info': discount_info
    }

    return render(request, 'apps/cart.html', context)

def apply_discount(request):
    code = request.POST.get('discount_code')
    discount = DiscountCode.objects.filter(code=code, active=True).first()

    if discount and (not discount.expires_at or discount.expires_at > timezone.now()):
        request.session['discount'] = {
            'code': discount.code,
            'percent': int(discount.discount_percent)
        }
        messages.success(request, f"🎉 Mã '{code}' đã được áp dụng! Giảm {discount.discount_percent}%")
    else:
        request.session['discount'] = None
        messages.error(request, "❌ Mã giảm giá không hợp lệ hoặc đã hết hạn.")

    return redirect('cart')

from django.contrib.auth import authenticate, login ,logout as auth_logout ,decorators
from django.utils import timezone

@decorators.login_required(login_url='login')
def checkOut(request):
    if request.user.is_authenticated:
        customer = request.user
        order, _ = Order.objects.get_or_create(user=customer, complete=False)
        items = order.oderitem_set.all()  # Sửa chính tả ở đây

        # Lấy giá gốc
        total_before_discount = order.get_cart_total()

        # Lấy phần giảm giá từ session, mặc định là {}
        discount = request.session.get("discount") or {}
        discount_percent = int(discount.get("percent", 0))
        discount_code = discount.get("code", "")

        # Tính số tiền được giảm
        discount_amount = round(total_before_discount * discount_percent / 100, 2)

        # Tính tổng sau giảm
        total_after_discount = round(total_before_discount - discount_amount, 2)


        context = {
            "order": order,
            "items": items,
            "total_before_discount": total_before_discount,
            "discount_percent": discount_percent,
            "discount_amount": discount_amount,
            "total_after_discount": total_after_discount,
            "discount_code": discount_code,

        }

        return render(request, "apps/check_out.html", context)

def searched(request):
    if request.user.is_authenticated:
        customer = request.user
        order, _ = Order.objects.get_or_create(user=customer, complete=False)
    else:
        order = {'get_cart_items': 0, 'get_cart_total': 0}
    searched = request.POST.get('search')
    keys = Product.objects.filter(name__icontains= searched)
    products = Product.objects.all()

    status_search_on = "show"
    status_search_off = "hidden"
    if not  keys.exists():
        searched =" sản phẩm k tồn tại"
        status_search_on = "hidden"
        status_search_off = "show"
        keys =products
    context = {'keys':keys,'searched':searched,'status_search_on':status_search_on,'status_search_off':status_search_off,'products':products,'order':order}
    return render(request,'apps/seached_list.html',context)

def more (request):
    if request.user.is_authenticated:
        customer = request.user
        order, _ = Order.objects.get_or_create(user=customer, complete=False)
    else:
        order = {'get_cart_items': 0, 'get_cart_total': 0}
    more_id = request.GET.get('more_id')
    more = More.objects.get(id=more_id)
    beauties = Beauty.objects.filter(more_id=more.id)
    Spirituals = Spiritual.objects.filter(more_id=more.id)
    imgs= MoreImage.objects.filter(more_id=more.id)
    context = {'more':more,'beauties':beauties,'Spirituals':Spirituals,'imgs':imgs,'order':order}
    print(beauties)
    print("Số lượng:", beauties.count())
    return  render(request,'apps/more.html',context)

def view_more(request):
    if request.user.is_authenticated:
        customer = request.user
        order, _ = Order.objects.get_or_create(user=customer, complete=False)
    else:
        order = {'get_cart_items': 0, 'get_cart_total': 0}
    active_category = request.GET.get('category')
    products = Product.objects.filter(category__name=active_category)

    context={'products':products,'active_category':active_category,'order':order}
    return render(request,'apps/view_more.html',context)


from django.http import JsonResponse

def comment(request):
    if request.method != "POST":
        return JsonResponse({"error": "❌ Phương thức không hợp lệ"}, status=405)

    product_id = request.POST.get("product_id")
    if not product_id:
        return JsonResponse({"error": "❌ Không có ID sản phẩm"}, status=400)

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return JsonResponse({"error": "❌ Sản phẩm không tồn tại"}, status=404)

    user = request.user
    if not user.is_authenticated:
        return JsonResponse({"error": "⚠️ Vui lòng đăng nhập để bình luận"}, status=403)

    form = PostForm(request.POST)
    if form.is_valid():
        review = form.save(commit=False)
        review.customer = user
        review.product = product
        review.save()
        return JsonResponse({"message": "✅ Bình luận đã được gửi thành công!"})
    else:
        return JsonResponse({"error": "⚠️ Gửi không thành công, vui lòng kiểm tra thông tin."}, status=400)





def viewComany(request):
    return render(request,'apps/information_company.html')

def product_detail(request):

            if request.user.is_authenticated:
                customer = request.user
                order, created = Order.objects.get_or_create(user=customer, complete=False)

            else:
                order = {'get_cart_items': 0, 'get_cart_total': 0}
            id = request.GET.get('product_id')

            c = Product.objects.get(id=id)
            products = Product.objects.filter(id=id)
            c.view +=1
            c.save()
            form = PostForm()
            related_products = Product.objects.filter(category=c.category).exclude(id=c.id)[:4]
            comment= CustomerReview.objects.filter(product__id=c.id)


            context = {'product': products,'related_products':related_products,'form':form,'comment':comment,'order':order}
            return render(request,'apps/product_detail.html',  context )

@decorators.login_required(login_url='login')
def bill(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            customer = request.user
            name = request.POST.get('full_name')
            address = request.POST.get('address')
            phone = request.POST.get('mobile')

            from datetime import datetime
            order, create = Order.objects.get_or_create(user=customer, complete=False)
            items = order.oderitem_set.all()
            information = ShippingAddress.objects.create(order=order, address=address, mobile=phone,full_name=name)

    else :
        order = {'get_cart_items': 0, 'get_cart_total': 0}
        information = None
    categories = Category.objects.filter(sub_category__isnull=False)

    return render(request, 'apps/bill.html',{'information':information,'items':items,'categories':categories,'order':order})



import json
from django.views.decorators.csrf import csrf_exempt
def updateItem(request):
    print("Method:", request.method)
    print("Raw body:", request.body)
    #  in ra phương thức bên js gửi là gì trên terminal
    #  in ra json bên js gửi
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid method'}, status=405)

    data = json.loads(request.body)
    #  gán biến bên js gửi sang là json chuyển sang dạng dictionary  bằng cách
    #  json.loads(request.body : chuyển từ json sang dictionary
    print("Parsed data:", data)
    #  in ra dạng đã chuyển đổi

    productId = data.get('productId')
    #  lấy id sp đã đc gửi
    action = data.get('action')
    #  lấy hành động

    if not productId or not action:
        return JsonResponse({'error': 'Missing productId or action'}, status=400)
    #  nếu k có 1 trong 2 gửi vể sẽ báo nỗi
    customer = request.user
    #  lấy thông tin người dùng hiện tại
    product = Product.objects.get(id=productId)
    #  lấy sp theo yêu cầu của json gửi productId
    order, created = Order.objects.get_or_create(user=customer, complete=False)
    #  tìm đơn hàng của khách hàng nếu k có thì tạo thêm
    orderItem, created = OderItem.objects.get_or_create(order=order, product=product)
    #  tìm từng item một nếu k có thì tạo thêm
    if action == 'add':
        orderItem.quantity += 1
    #      là phương thhwucs json gửi là add thì số lượng sản phẩm công 1
    elif action == 'remove':
        orderItem.quantity -= 1
    elif action == 'delete':
        orderItem.quantity = 0
    orderItem.save()


    # lưu thay đổi

    if orderItem.quantity <= 0:
        orderItem.delete()
    #     nếu là 0 xóa khỏi giỏ hàng

    # Tính lại tổng số lượng sản phẩm trong giỏ
    total_items = order.get_cart_items

    return JsonResponse({'message': 'Thêm thành công!', 'cart_total': total_items})


def updateQuantity(request):
    if request.method == "POST":
        customer = request.user
        id = request.POST.get('productId')
        product = Product.objects.get(id=id)
        quantity = request.POST.get('quantity')

        # Lấy đơn hàng chưa hoàn tất
        order, created = Order.objects.get_or_create(user=customer, complete=False)
        orderItem, _ = OderItem.objects.get_or_create(order=order, product=product)

        # Cập nhật số lượng
        orderItem.quantity += int(quantity)
        orderItem.save()

        # Lấy lại danh sách sản phẩm trong giỏ
        items = order.oderitem_set.all()

        # ✅ Tính lại tổng tiền có áp dụng giảm giá
        cart_total = get_cart_total(request, order.get_cart_total())
        discount_info = request.session.get('discount') or {}

        # Truyền đầy đủ context về template
        context = {
            'orderItem': orderItem,
            'items': items,
            'order': order,
            'cart_total': cart_total,
            'discount_info': discount_info
        }

        return render(request, 'apps/cart.html', context)

def autocomplete(request):
    term = request.GET.get('term', '')
    # lấy giá trị bên người dùng nhập vào nếu k có sẽ trả về rỗng ""
    results = Product.objects.filter(name__icontains=term)[:5]
    #  câu lệnh truy vấn lọc các phần tử  lây các sản phẩm
    data = [item.name for item in results]
    # lọc ra tên của những chữ cái nhập vào mà trunhf khớp
    #  lấy tên các sản phẩm trả về dưới dạng danh sách
    return JsonResponse(data, safe=False)

