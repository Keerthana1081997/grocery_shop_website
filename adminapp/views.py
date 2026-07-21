from django.shortcuts import render, redirect
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from adminapp.models import *
from webapp.models import contactdb
from django.contrib import messages

# Create your views here.

def dashboard(request):
    return render(request, 'dashboard.html')
def add_category(request):
    return render(request, 'add_category.html')
def view_category(request):
    data = categoryDb.objects.all()
    return render(request, 'view_category.html',{'data':data})

def save_category(request):
    if request.method == "POST":
        name = request.POST.get("cname")
        descr = request.POST.get("descr")
        img = request.FILES['image']
        obj = categoryDb(name=name,descr=descr,image=img)
        obj.save()
        messages.success(request,"Category Added Successfully")
        return redirect(add_category)

def edit_category(request,c_id):
    data = categoryDb.objects.get(id=c_id)
    return render(request, 'edit_category.html',{'data':data})

def delete_category(request,c_id):
    data = categoryDb.objects.filter(id=c_id)
    data.delete()
    messages.success(request, "Category Deleted Successfully")
    return redirect(view_category)
def update_category(request,c_id):
    if request.method == "POST":
        name = request.POST.get("cname")
        descr = request.POST.get("descr")
        try:
            img = request.FILES['image']
            obj = FileSystemStorage()
            file = obj.save(img.name, img)

        except MultiValueDictKeyError:
            file =categoryDb.objects.get(id=c_id).image

        categoryDb.objects.filter(id=c_id).update(name=name, descr=descr, image=file)
        messages.success(request, "Category Updated Successfully")
        return redirect(view_category)

def login_page(request):
    return render(request, 'login.html')

def admin_login(request):
    if request.method == "POST":
        uname = request.POST.get("username")
        pswd = request.POST.get("password")
        if User.objects.filter(username__contains = uname).exists():
            x = authenticate(username = uname,password = pswd)
            if x is not None:
                login(request,x)
                request.session["username"] =uname
                request.session["password"] = pswd
                messages.success(request, "Welcome to Grocery Admin Dashboard")
                print("Login Successful")
                return redirect(dashboard)
            else:
                messages.warning(request, "Incorrect Username or Password")
                print("Please enter the correct username and password")
                return redirect(login_page)
        else:
            messages.success(request, "Username doesn't exist")
            print("Username not found")
            return redirect(login_page)

def admin_logout(request):
    del request.session["username"]
    del request.session["password"]
    return redirect(login_page)

            # * * * * * * * * * * * * * * * * *     Products     * * * * * * * * * * * * * * * * * * * * * * * *

def add_products(request):
    categories = categoryDb.objects.all()
    return render(request,'add_products.html', {'categories':categories})
def view_products(request):
    pdata = productDb.objects.all()
    return render(request,'view_products.html', {'pdata':pdata})
def save_products(request):
    if request.method == "POST":
        prod_category = request.POST.get("c_name")
        prod_name = request.POST.get("p_name")
        prod_descr = request.POST.get("descr")
        prod_price = request.POST.get("price")
        prod_image = request.FILES['image']
        obj = productDb(prod_category=prod_category,prod_name=prod_name,prod_descr=prod_descr,
                         prod_price=prod_price,prod_image=prod_image)
        obj.save()
        messages.success(request, "Product Added Successfully")
        return redirect(add_products)

def edit_products(request,p_id):
    pdata = productDb.objects.get(id=p_id)
    categories = categoryDb.objects.all()
    return render(request, 'edit_products.html',{'pdata':pdata,'categories':categories})

def delete_products(request,p_id):
    pdata = productDb.objects.filter(id=p_id)
    pdata.delete()
    messages.success(request, "Product Deleted Successfully")
    return redirect(view_products)
def update_products(request,p_id):
    if request.method == "POST":
        prod_category = request.POST.get("c_name")
        prod_name = request.POST.get("p_name")
        prod_descr = request.POST.get("descr")
        prod_price = request.POST.get("price")

        try:
            prod_image = request.FILES['image']
            obj = FileSystemStorage()
            file = obj.save(prod_image.name, prod_image)

        except MultiValueDictKeyError:
            file = productDb.objects.get(id=p_id).prod_image

        productDb.objects.filter(id=p_id).update(prod_category=prod_category, prod_name=prod_name,
                                                 prod_descr=prod_descr,prod_price=prod_price,prod_image=file)
        return redirect(view_products)
def user_contact(request):
    data = contactdb.objects.all()
    return render(request,'User_Contact.html', {'data':data})

def delete_data(request,u_id):
    udata = contactdb.objects.filter(id=u_id)
    udata.delete()
    return redirect(user_contact)