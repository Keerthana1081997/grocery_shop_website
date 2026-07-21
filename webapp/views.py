from django.shortcuts import render, redirect
from adminapp.models import categoryDb,productDb
from webapp.models import *
import razorpay
from django.contrib import messages



# Create your views here.

def home_page(request):
    categories = categoryDb.objects.all()
    new_categories=categoryDb.objects.all()[:4]
    products=productDb.objects.all()[:8]
    vegetables= productDb.objects.filter(prod_category='Vegetables')
    # calculating cart items count
    cart_total =0
    uname=request.session.get('name')
    if uname:
        cart_total=cartDb.objects.filter(Username = uname).count()
    context={
        'categories': categories,
        'products': products,
        'vegetables': vegetables,
        'new':new_categories,
        'cart_total':cart_total
    }
    return render(request,'Home.html',context)
def about_page(request):
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        context = {
            'categories': categories,
            'cart_total': cart_total,
        }
    return render(request,'About.html', context)
def contact_page(request):
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        context = {
            'categories': categories,
            'cart_total': cart_total
        }
    return render(request,'Contact.html',context)
def products_page(request):
    products = productDb.objects.all()
    feat_prod = productDb.objects.all()[:4]
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
    context={
        'products': products,
        'feat_prod': feat_prod,
        'categories':categories,
        'cart_total': cart_total
    }
    return render(request,'Products.html',context)
def filtered_page(request, cat_name):
    filtered = productDb.objects.filter(prod_category=cat_name)
    categories = categoryDb.objects.all()
    feat_prod = productDb.objects.all()[:4]
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()

    context ={
        'filtered': filtered,
        'categories':categories,
        'feat_prod': feat_prod,
        'cart_total': cart_total

    }

    return render(request,'Filtered_Products.html', context)
def single_page(request, pro_id):
    categories = categoryDb.objects.all()
    products = productDb.objects.get(id=pro_id)
    featured = productDb.objects.all()[:4]
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()

    context ={
        'products': products,
        'item': categories,
        'feat': featured,
        'cart_total': cart_total,
        'categories': categories,

    }
    return render(request,'Single_Item.html', context)
def cart_page(request):
    products=cartDb.objects.filter(Username = request.session['name'])
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
    # Calculation of total amount
        sub_total =0
        delivery_charge=0
        total_amount =0
        for i in products:
            sub_total +=i.Total_price
            if sub_total >= 2000:
                delivery_charge=0
            elif sub_total >= 1000:
                delivery_charge=30
            elif sub_total >= 500:
                delivery_charge=50
            else:
                delivery_charge = 100
            total_amount = sub_total + delivery_charge

        context = {
            'categories': categories,
            'cart_total': cart_total,
            'products': products,
            'sub_total': sub_total,
            'delivery_charge':delivery_charge,
            'total_amount':total_amount,
        }
    return render(request,'Cart.html', context)
def checkout_page(request):
    categories = categoryDb.objects.all()
    data = cartDb.objects.filter(Username=request.session['name'])
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        # Calculation of total amount
        sub_total = 0
        delivery_charge = 0
        total_amount = 0
        for i in data:
            sub_total += i.Total_price
            if sub_total >= 2000:
                delivery_charge = 0
            elif sub_total >= 1000:
                delivery_charge = 30
            elif sub_total >= 500:
                delivery_charge = 50
            else:
                delivery_charge = 100
            total_amount = sub_total + delivery_charge
        context = {
            'categories': categories,
            'cart_total': cart_total,
            'data':data,
            'sub_total':sub_total,
            'delivery_charge':delivery_charge,
            'total_amount':total_amount,
        }
    return render(request,'Checkout.html',context)
def user_registration(request):
    return render(request,'Registration.html')
def save_comments(request):
    if request.method == "POST":
        con_name=request.POST.get("name")
        con_email =request.POST.get("email")
        con_subject=request.POST.get("subject")
        con_message=request.POST.get("message")
        obj=contactdb(con_name=con_name,con_email=con_email,con_subject=con_subject,con_message=con_message)
        obj.save()
        return redirect(contact_page)

def save_user(request):
    if request.method == "POST":
        uname =request.POST.get("name")
        email=request.POST.get("email")
        password =request.POST.get("password")
        re_password = request.POST.get("re_password")
        obj=registrationDb(name=uname,email=email,password=password,re_password=re_password)
        if registrationDb.objects.filter(name=uname).exists():
            print("Username already exists")
            return redirect(user_registration)
        elif  registrationDb.objects.filter(email=email).exists():
           print("Email already exists")
           return redirect(user_registration)
        else:
            obj.save()
            return redirect(user_registration)
def user_login(request):
    if request.method == "POST":
        uname = request.POST.get("name")
        password = request.POST.get("password")
        if registrationDb.objects.filter(name=uname,password=password).exists():
            request.session['name']=uname
            request.session['password']=password
            return redirect(home_page)
        else:
            print("Username doesn't exists")
            return redirect(user_registration)
    else:
        print("Invalid password")
        return redirect(user_registration)
def terms(request):
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        context = {
            'categories': categories,
            'cart_total': cart_total,
        }
    return render(request,'terms.html',context)
def return_policy(request):
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        context = {
            'categories': categories,
            'cart_total': cart_total,
        }
    return render(request,'return_policy.html',context)
def privacy(request):
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        context = {
            'categories': categories,
            'cart_total': cart_total,
        }
    return render(request,'privacy.html',context)
def faq(request):
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        context = {
            'categories': categories,
            'cart_total': cart_total,
        }
    return render(request,'faq.html',context)
def user_logout(request):
    del request.session["name"]
    del request.session["password"]
    return redirect(user_registration)



def save_cart(request):
    if request.method == "POST":
        username = request.POST.get("username")
        product_name= request.POST.get("p_name")
        quantity = request.POST.get("quantity")
        price = request.POST.get("price")
        total_price = request.POST.get("total")
        products = productDb.objects.filter(prod_name = product_name).first()
        img= products.prod_image if products else None
        obj= cartDb(Username=username,ProductName=product_name,Quantity=quantity,price=price,
                    Total_price=total_price,Prod_image =img)
        obj.save()
        return redirect(cart_page)


def delete_cart(request,car_id):
    cdata = cartDb.objects.filter(id=car_id)
    cdata.delete()
    return redirect(cart_page)


def save_order(request):
    if request.method=="POST":
        first_name = request.POST.get("first_name")
        last_name =request.POST.get("last_name")
        email =request.POST.get("email")
        place=request.POST.get("place")
        address=request.POST.get("address")
        mobile=request.POST.get("mobile")
        state=request.POST.get("state")
        pin=request.POST.get("pin")
        total_price =request.POST.get("total_price")
        name =request.POST.get("name")
        obj=orderDb(First_Name=first_name,Last_Name=last_name,Email=email,Place=place,Address=address,
                    Mobile=mobile,State=state,Pin=pin,Total_Price=total_price,name=name)
        obj.save()
        #clear cart
        uname = request.session.get('name')
        cartDb.objects.filter(Username=uname).delete()
        return redirect(payment)

def payment(request):
    categories = categoryDb.objects.all()
    # calculating cart items count
    cart_total = 0
    uname = request.session.get('name')
    if uname:
        cart_total = cartDb.objects.filter(Username=uname).count()
        #Adding details for payment
        #Retrieve the data from orderDb with the specified ID
        customer = orderDb.objects.order_by('-id').first()
        # get the amount of the specified customer
        payy = customer.Total_Price
        amount = int(payy * 100)
        pay_str = str(amount)
        if request.method =="POST":
            order_currency = 'INR'
            client = razorpay.Client(
                auth =('rzp_test_0ib0jPwwZ7I1lT','VjHNO5zKeKxz8PYe7VnzwxMR')
            )
            payment = client.order.create({
                "amount":amount,
                "currency": order_currency,

            })

        context = {
            'categories': categories,
            'cart_total': cart_total,
            'pay_str': pay_str,

        }
        return render(request,'Payment.html',context)

def success_alert(request):
    messages.success(request, "Payment Done Successfully")
    return redirect(home_page)