from rest_framework.generics import ListAPIView, RetrieveAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .serializers import HotelSerializer, RegionSerializer
from .models import Hotel, Region

class HotelsListView(ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

class ViewOneHotel(RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

class HotelsListCreateView(ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

class RegionListView(ListAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer

class HotelsDetail(RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer