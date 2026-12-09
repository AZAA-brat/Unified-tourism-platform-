from django.urls import path
from .views import HotelsListCreateView, RegionListView, HotelsDetail

urlpatterns = [
    path("hotels/", HotelsListCreateView.as_view()),
    path("hotels/<int:pk>/", HotelsDetail.as_view()),
    path("regions/", RegionListView.as_view())
]