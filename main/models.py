from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator

class Suv(models.Model):
    brend = models.CharField(max_length=255)
    narx = models.FloatField(validators=[MinValueValidator(0.0)])
    litr = models.FloatField(validators=[MinValueValidator(0.0)])
    batafsil = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.brend} ({self.litr}L)"

class Mijoz(models.Model):
    ism = models.CharField(max_length=255)
    tel = models.CharField(max_length=20)
    manzil = models.TextField()
    qarz = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])

    def __str__(self):
        return f"{self.ism} - {self.tel}"

class AdminUser(AbstractUser):  # talab bo'yicha AbstractUser
    ism = models.CharField(max_length=255, blank=True, null=True)  # optional, username ham bor
    yosh = models.PositiveIntegerField(blank=True, null=True)
    ish_vaqti = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.username or self.ism or f"Admin {self.id}"

class Haydovchi(models.Model):
    ism = models.CharField(max_length=255)
    tel = models.CharField(max_length=20)
    smena = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.ism

class Buyurtma(models.Model):
    suv = models.ForeignKey(Suv, on_delete=models.SET_NULL, null=True, related_name='buyurtmalar')
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE, related_name='buyurtmalar')
    miqdor = models.FloatField(validators=[MinValueValidator(0.0)])
    umumiy_narx = models.FloatField(validators=[MinValueValidator(0.0)])
    qachon = models.DateTimeField(auto_now_add=True)
    admin = models.ForeignKey(AdminUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='qabul_qilgan_buyurtmalar')
    haydovchi = models.ForeignKey(Haydovchi, on_delete=models.SET_NULL, null=True, blank=True, related_name='yuklangan_buyurtmalar')

    def __str__(self):
        return self.suv

