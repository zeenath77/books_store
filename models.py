from django.db import models
from django.urls import reverse

class Book(model.Model):
    title = models.CharField(max_length = 200)
    author = models.CharField(max_length = 200)
    description = models.CharField(max_length = 500, default=None)
    price = models.CharField(null=True, blank=True)
    image_url = models.CharField(max_length = 2083, default=false)
    follow_author = models.CharField(max_length = 2083, default=True)
    book_available = models.BooleanField(default=False)

    def str(self):
        return self.title
    
class Order(models.Model):
    product = models.ForeignKey(Book, max_length=200, null=True, blank=True, on_delete =models.SET_NULL)
    created = models.DateTimeField(auto_now_add=True)

    def str(self):
        return self.product.title
    

