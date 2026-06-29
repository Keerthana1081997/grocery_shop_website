from django.db import models

# Create your models here.

class contactdb(models.Model):
    con_name = models.CharField(max_length=100,null=True,blank=True)
    con_email = models.CharField(max_length=100,null=True,blank=True)
    con_subject = models.CharField(max_length=100,null=True,blank=True)
    con_message = models.CharField(max_length=100,null=True,blank=True)
class registrationDb(models.Model):
    name = models.CharField(max_length=100,null=True,blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    password = models.CharField(max_length=100, null=True, blank=True)
    re_password= models.CharField(max_length=100, null=True, blank=True)
class cartDb(models.Model):
    Username = models.CharField(max_length=100,null=True,blank=True)
    ProductName = models.CharField(max_length=100,null=True,blank=True)
    Quantity = models.IntegerField(null=True,blank=True)
    price = models.IntegerField(null=True,blank=True)
    Total_price = models.IntegerField(null=True,blank=True)
    Prod_image = models.ImageField(upload_to="image_profile",null=True,blank=True)
