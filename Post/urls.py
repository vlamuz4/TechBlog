from django.contrib import admin
from django.urls import path
from blog.views import home_view, about_view, contact_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view),
    path('about/', about_view),
    path('contact/', contact_view),
]

