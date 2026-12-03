from django.urls import path
from .views import HotelsListCreateView, ViewOneHotel
urlpatterns = [
    path("hotels/", HotelsListCreateView.as_view()),
    path("hotels/<int:pk>/", ViewOneHotel.as_view())
]