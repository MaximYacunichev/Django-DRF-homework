import django_filters
from django_filters import rest_framework as filters

from .models import Advertisement


class AdvertisementFilter(filters.FilterSet):
    """Фильтры для объявлений."""
    created_at = django_filters.DateFromToRangeFilter(
        field_name='created_at',
        lookup_expr='date'
    )
    status = filters.CharFilter()


    class Meta:
        model = Advertisement
        fields = ['created_at', 'status']
