from django.db import models

# Create your models here.

class categoryDb(models.Model):
    name = models.CharField(max_length=100,null=True,blank=True)
    descr = models.CharField(max_length=100,null=True,blank=True)
    image = models.ImageField(upload_to='category_profile', null=True,blank=True)
class productDb(models.Model):
    prod_category = models.CharField(max_length=100, null=True, blank=True)
    prod_name = models.CharField(max_length=100, null=True, blank=True)
    prod_descr = models.CharField(max_length=100, null=True, blank=True)
    prod_price = models.IntegerField(null=True, blank=True)
    prod_image = models.ImageField(upload_to='category_profile', null=True, blank=True)
