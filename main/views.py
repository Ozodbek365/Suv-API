from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .serializers import *


auth_classes = [JWTAuthentication]
perm_classes = [IsAuthenticated]


class SuvListCreateAPIView(APIView):
    authentication_classes = auth_classes
    permission_classes = perm_classes

    def get(self, request):
        suvl = Suv.objects.all()
        serializer = SuvSerializer(suvl, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SuvSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class SuvDetailAPIView(APIView):
    authentication_classes = auth_classes
    permission_classes = perm_classes

    def get_object(self, pk):
        return get_object_or_404(Suv, pk=pk)

    def get(self, request, pk):
        suv = self.get_object(pk)
        serializer = SuvSerializer(suv)
        return Response(serializer.data)

    def put(self, request, pk):
        suv = self.get_object(pk)
        serializer = SuvSerializer(suv, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        suv = self.get_object(pk)
        serializer = SuvSerializer(suv, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        suv = self.get_object(pk)
        suv.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MijozListCreateAPIView(APIView):
    authentication_classes = auth_classes
    permission_classes = perm_classes

    def get(self, request):
        q = request.query_params.get('search')
        qs = Mijoz.objects.all()
        if q:
            qs = qs.filter(Q(ism__icontains=q) | Q(tel__icontains=q))
        serializer = MijozSerializer(qs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MijozSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class MijozDetailAPIView(APIView):
    authentication_classes = auth_classes
    permission_classes = perm_classes

    def get_object(self, pk):
        return get_object_or_404(Mijoz, pk=pk)

    def get(self, request, pk):
        obj = self.get_object(pk)
        serializer = MijozSerializer(obj)
        return Response(serializer.data)

    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = MijozSerializer(obj, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        obj = self.get_object(pk)
        serializer = MijozSerializer(obj, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        obj = self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination


class BuyurtmaPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'


class BuyurtmaListCreateView(generics.ListCreateAPIView):
    queryset = Buyurtma.objects.all().order_by('-qachon')
    serializer_class = BuyurtmaSerializer
    authentication_classes = auth_classes
    permission_classes = perm_classes
    pagination_class = BuyurtmaPagination
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['suv', 'mijoz']
    ordering_fields = ['qachon']


class BuyurtmaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = BuyurtmaSerializer
    authentication_classes = auth_classes
    permission_classes = perm_classes



class AdminListView(generics.ListAPIView):
    queryset = AdminUser.objects.all()
    serializer_class = AdminSerializer
    authentication_classes = auth_classes
    permission_classes = perm_classes

class AdminDetailView(generics.RetrieveAPIView):
    queryset = AdminUser.objects.all()
    serializer_class = AdminSerializer
    authentication_classes = auth_classes
    permission_classes = perm_classes



class HaydovchiListView(generics.ListAPIView):
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer
    authentication_classes = auth_classes
    permission_classes = perm_classes


class HaydovchiDetailView(generics.RetrieveAPIView):
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer
    authentication_classes = auth_classes
    permission_classes = perm_classes

