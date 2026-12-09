from rest_framework.generics import ListAPIView, RetrieveAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from drf_spectacular.utils import extend_schema
from .serializers import HotelSerializer, RegionSerializer
from .models import Hotel, Region

class HotelsListView(ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

class ViewOneHotel(RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

@extend_schema(tags=["Hotels"])
class HotelsListCreateView(ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

    @extend_schema(description="Return all hotels")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

class RegionListView(ListAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer

class HotelsDetail(RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer