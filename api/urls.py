from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from . import views


router = DefaultRouter()
router.register(r'people', views.PersonViewSet)
router.register(r'eras', views.EraViewSet)
router.register(r'quotes', views.QuoteViewSet)
router.register(r'influences', views.InfluenceViewSet)
router.register(r'works', views.WorkViewSet)
router.register(r'categories', views.CategoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('schema/', include([
        path('', SpectacularAPIView.as_view(), name='schema'),
        path('swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui')
    ])),
]