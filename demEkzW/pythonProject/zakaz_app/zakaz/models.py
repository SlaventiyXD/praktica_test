from tkinter.messagebox import RETRY

from django.db import models

# Create your models here.

class NameTovar(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class EdinIzm(models.Model):
    name = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Postavshik(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Proizvoditel(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Tovar(models.Model):
    name = models.ForeignKey(NameTovar, on_delete=models.CASCADE)
    edin_izm = models.ForeignKey(EdinIzm, on_delete=models.CASCADE)
    price = models.IntegerField()
    postavshik = models.ForeignKey(Postavshik, on_delete=models.CASCADE)
    proizvoditel = models.ForeignKey(Proizvoditel, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    sale = models.IntegerField()
    quantity = models.IntegerField()
    description = models.TextField()
    photo = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def discount_price(self):
        discount_price = self.price - (self.price / 100 * self.sale)
        return discount_price

class Rol(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Fio(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class User(models.Model):
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE)
    fio = models.ForeignKey(Fio, on_delete=models.CASCADE)
    login = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=20)

    def __str__(self):
        return self.fio

class Adreess(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Status(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Zakaz(models.Model):
    number = models.CharField(max_length=100)
    artikul = models.ForeignKey(Tovar, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    date_zakaz = models.DateField()
    date_vidachi = models.DateField()
    adres = models.ForeignKey(Adreess, on_delete=models.CASCADE)
    fio_client = models.ForeignKey(User, on_delete=models.CASCADE)
    kod_poluchenia = models.CharField(max_length=3)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
