from django.urls import path
from .views import (
    DoctorDetailView,
    DoctorListCreateView,
    LoginView,
    MappingByPatientOrDeleteView,
    MappingListCreateView,
    PatientDetailView,
    PatientListCreateView,
    RegisterView,
)

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='auth-register'),
    path('auth/login/', LoginView.as_view(), name='auth-login'),
    path('patients/', PatientListCreateView.as_view(), name='patient-list-create'),
    path('patients/<int:pk>/', PatientDetailView.as_view(), name='patient-detail'),
    path('doctors/', DoctorListCreateView.as_view(), name='doctor-list-create'),
    path('doctors/<int:pk>/', DoctorDetailView.as_view(), name='doctor-detail'),
    path('mappings/', MappingListCreateView.as_view(), name='mapping-list-create'),
    path('mappings/<int:pk>/', MappingByPatientOrDeleteView.as_view(), name='mapping-detail'),
]
