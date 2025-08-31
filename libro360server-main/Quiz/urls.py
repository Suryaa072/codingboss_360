
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('compiler/',include('compiler.urls')),
    path('quiz/',include('Quizapp.urls')),
    path('shop/',include('shop.urls')),
    path('chat/',include('chat.urls')),
    path('trainer/',include('trainer.urls')),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
