from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2,default=100.00, blank=True, null=True)
    size = models.CharField(max_length=10, blank=True, null=True)
    color = models.CharField(max_length=20, blank=True, null=True)
    product_image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    brand = models.ForeignKey('Brand', on_delete=models.CASCADE, related_name='products', blank=True, null=True)
    
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    products = models.ManyToManyField(Product, related_name='categories')
    product_image = models.ImageField(upload_to='category_images/', blank=True, null=True)
    
class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    description = models.TextField()    
    product_image = models.ImageField(upload_to='order_images/', blank=True, null=True)
    
class Customer(models.Model):
    first_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField()
    product_image = models.ImageField(upload_to='customer_images/', blank=True, null=True)
    
class Brand(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    brand_image = models.ImageField(upload_to='brand_images/', blank=True, null=True)





    def __str__(self):
        return self.name
