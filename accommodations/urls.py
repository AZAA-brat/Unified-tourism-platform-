from django.urls import path
from .views import HotelsListView, ViewOneHotel
urlpatterns = [
    path("hotels/", HotelsListView.as_view()),
    path("hotels/<int:pk>/", ViewOneHotel.as_view())
]