from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # make the blog list available at the site root as well
    path('', include('chat.urls', namespace='blog')),
    # also keep the explicit /blog/ prefix if desired
    path('blog/', include('chat.urls', namespace='blog')),
]