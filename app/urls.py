from django.urls import path
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
from app.views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router.register('StudentViewSet',StudentViewSet,basename='studentviewset')
router.register('SubjectViewSet',SubjectViewSet,basename='Subjectviewset')

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

]

urlpatterns += router.urls
