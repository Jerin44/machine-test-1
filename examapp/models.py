from django.db import models

class Category(models.Model):
    category_name=models.CharField(max_length=200)
    def __str__(self):
        return self.category_name

class Food(models.Model):
    food_name=models.CharField(max_length=200)
    price=models.IntegerField()
    quantity=models.IntegerField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    def __str__(self):
        return self.food_name

