from django.contrib import admin
from .models import Suv, Mijoz, AdminUser, Haydovchi, Buyurtma
from django.contrib.auth.admin import UserAdmin

admin.site.register(Suv)
admin.site.register(Mijoz)
admin.site.register(Haydovchi)
admin.site.register(Buyurtma)
@admin.register(AdminUser)
class CustomAdmin(UserAdmin):
    pass

