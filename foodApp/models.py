from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

# Create your models here.

class Item(models.Model):
    user_name = models.ForeignKey(User,models.CASCADE, default=1)
    item_name= models.CharField(max_length=200)
    item_desc = models.CharField(max_length=500)
    item_price = models.FloatField()
    item_image = models.CharField(max_length=500, default="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQXWerla0KNr2Vu-IMXfvB5icPVK55T-eBWfJ-iR0FNOQ-2rKyhS5AadUY&s")


    def get_absolute_url(self):
        return reverse('foodApp:index')


    def __str__(self):
        return self.item_name
