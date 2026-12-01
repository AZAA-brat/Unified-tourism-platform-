from rest_framework.generics import ListAPIView

from .serializers import HotelSerializer
from .models import Hotel

class HotelsListView(ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer
