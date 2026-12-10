from django.urls import path
from .views import HotelsListCreateView, RegionListView, HotelsDetail, RegionDetail

urlpatterns = [
    path("hotels/", HotelsListCreateView.as_view()),
    path("hotels/<int:pk>/", HotelsDetail.as_view()),
    path("regions/", RegionListView.as_view()),
    path("regions/<int:pk>", RegionDetail.as_view())
]