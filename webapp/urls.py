from os import name

from django.urls import path
from webapp import views

urlpatterns = [
    path('home/', views.home_page, name='home'),
    path('about/', views.about_page, name='about'),
    path('contact/',views.contact_page, name='contact'),
    path('products/', views.products_page, name='products'),
    path('single_item/<int:pro_id>/',views.single_page, name='single_item'),
    path('filtered/<cat_name>/',views.filtered_page,name='filtered'),
    path('cart/',views.cart_page, name='cart'),
    path('checkout/',views.checkout_page,name='checkout'),
    path('user_reg/',views.user_registration, name='user_reg'),
    path('save_comments/',views.save_comments,name='save_comments'),
    path('save_user/',views.save_user,name='save_user'),
    path('user_login/',views.user_login, name='user_login'),
    path('terms/',views.terms,name='terms'),
    path('privacy/',views.privacy,name='privacy'),
    path('return_policy/',views.return_policy,name='return_policy'),
    path('faq/',views.faq,name='faq'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('save_cart/',views.save_cart, name='save_cart'),
    path('del_cart/<int:car_id>/',views.delete_cart_pro,name='del_cart'),
    path('single/',views.single, name='single')

]