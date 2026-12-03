from django.urls import path
from .views import HotelsListCreateView, ViewOneHotel, RegionListView
urlpatterns = [
    path("hotels/", HotelsListCreateView.as_view()),
    path("hotels/<int:pk>/", ViewOneHotel.as_view()),
    path("regions/", RegionListView.as_view())
]