from django.contrib import admin

# Register your models here.
from .models import Product
admin.site.register(Product)
from .models import Category
admin.site.register(Category)
from .models import Order
admin.site.register(Order)
from .models import Customer
admin.site.register(Customer)
from .models import Brand
admin.site.register(Brand)

