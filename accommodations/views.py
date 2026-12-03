from rest_framework.generics import ListAPIView, RetrieveAPIView, ListCreateAPIView

from .serializers import HotelSerializer
from .models import Hotel

class HotelsListView(ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

class ViewOneHotel(RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

class HotelsListCreateView(ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer