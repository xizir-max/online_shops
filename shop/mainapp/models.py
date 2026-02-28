from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Product(models.Model):
    category = models.ForeignKey(
        Category,                       
        on_delete=models.SET_NULL,      
        null=True,                      
        blank=True,                     
        related_name='products',        
        verbose_name="Категория"
    )
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=3)
    photo = models.ImageField()

    def __str__(self):
        return self.name



class Client(models.Model):
    name = models.CharField(max_length=200, blank=True)
    number = models.CharField(max_length=13, blank=True)
    email = models.CharField(max_length=200)
    text = models.TextField(blank=True)
    
    def __str__(self):
        return self.name
    





class Comment(models.Model):
    Product = models.ForeignKey(
        Product,                       
        on_delete=models.SET_NULL,      
        null=True,                      
        blank=True,                     
    )
    name = models.CharField(max_length=100)
    text = models.TextField()

    def __str__(self):
        return self.name
    




