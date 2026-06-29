from django.shortcuts import render, redirect
from adminapp.models import categoryDb,productDb
from webapp.models import *


# Create your views here.

def home_page(request):
    categories = categoryDb.objects.all()
    new_categories=categoryDb.objects.all()[:4]
    products=productDb.objects.all()[:8]
    vegetables= productDb.objects.filter(prod_category='Vegetables')
    context={
        'categories': categories,
        'products': products,
        'vegetables': vegetables,
        'new':new_categories,
    }
    return render(request,'Home.html',context)
def about_page(request):
    return render(request,'About.html')
def contact_page(request):
    return render(request,'Contact.html')
def products_page(request):
    products = productDb.objects.all()
    feat_prod = productDb.objects.all()[:4]
    categories = categoryDb.objects.all()
    context={
        'products': products,
        'feat_prod': feat_prod,
        'categories':categories,
    }
    return render(request,'Products.html',context)
def filtered_page(request, cat_name):
    filtered = productDb.objects.filter(prod_category=cat_name)
    categories = categoryDb.objects.all()
    feat_prod = productDb.objects.all()[:4]
    context ={
        'filtered': filtered,
        'categories':categories,
        'feat_prod': feat_prod,

    }

    return render(request,'Filtered_Products.html', context)
def single_page(request, pro_id):
    categories = categoryDb.objects.all()
    products = productDb.objects.get(id=pro_id)
    featured = productDb.objects.all()[:4]
    context ={
        'products': products,
        'item': categories,
        'feat': featured,

    }
    return render(request,'Single_Item.html', context)
def cart_page(request):
    products=cartDb.objects.all()
    return render(request,'Cart.html', {'products':products})
def checkout_page(request):
    return render(request,'Checkout.html')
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
    return render(request,'terms.html')
def return_policy(request):
    return render(request,'return_policy.html')
def privacy(request):
    return render(request,'privacy.html')
def faq(request):
    return render(request,'faq.html')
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


def delete_cart_pro(request,car_id):
    cdata = contactdb.objects.filter(id=car_id)
    cdata.delete()
    return redirect(cart_page)

def single(request):
    return render(request,'single.html')