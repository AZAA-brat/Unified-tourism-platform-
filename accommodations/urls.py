from django.urls import path
from .views import HotelsListView
urlpatterns = [
    path("hotels/", HotelsListView.as_view())
]