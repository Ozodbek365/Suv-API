from rest_framework import serializers
from .models import Suv, Mijoz, AdminUser, Haydovchi, Buyurtma

class SuvSerializer(serializers.ModelSerializer):
    class Meta:
        model = Suv
        fields = '__all__'

    def validate_litr(self, value):
        if value > 19:
            raise serializers.ValidationError("Bunday katta litrlarda suv sotilmaydi")
        return value


class MijozSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mijoz
        fields = '__all__'


class AdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdminUser
        fields = ('id','username','ism','yosh','ish_vaqti')


    def validate_yosh(self, value):
        if value is not None and value < 19:
            raise serializers.ValidationError("Yoshingiz mos kelmaydi")
        return value


class HaydovchiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Haydovchi
        fields = '__all__'


class BuyurtmaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Buyurtma
        fields = '__all__'
        read_only_fields = ('qachon',)


    def validate(self, data):
        mijoz = data.get('mijoz') or (self.instance.mijoz if self.instance else None)
        if mijoz and mijoz.qarz > 500000:
            raise serializers.ValidationError("Qarzingiz juda ko'p, buyurtma qilolmaysiz!")
        return data
