from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from drf_spectacular.utils import extend_schema
from .serializers import HotelSerializer, RegionSerializer
from .models import Hotel, Region
from .pagination import HotelPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

@extend_schema(tags=["Hotels"])
class HotelsListCreateView(ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter,]
    ordering_fields = ["name", "min_price", "region__name"]
    ordering = ["-min_price"]
    search_fields = ["name", "region__name"]
    filterset_fields = ("region", "name", "min_price", "working_hours")
    pagination_class = HotelPagination

    @extend_schema(description="Return all hotels")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

class RegionListView(ListCreateAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer

class RegionDetail(RetrieveUpdateDestroyAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer

class HotelsDetail(RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer