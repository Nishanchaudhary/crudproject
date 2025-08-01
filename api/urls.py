from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import *
from api import views
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView


# creating a router object
router = DefaultRouter()

# registering the viewsets with the router
router.register('students', views.StudentViewSet, basename='student')
router.register('courses', views.CourseViewSet, basename='course')
router.register('instructors', views.InstructorViewSet, basename='instructor')
router.register('enrollments', views.EnrollmentViewSet, basename='enrollment')
router.register('attendances', views.AttendanceViewSet, basename='attendance')

urlpatterns = [
    path('<str:version>/register/', RegisterView.as_view(), name='register'),
    path('<str:version>/login/', TokenObtainPairView.as_view(serializer_class=CustomTokenObtainPairSerializer), name='login'),
    path('<str:version>/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('<str:version>/', include(router.urls)),
]