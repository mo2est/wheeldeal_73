import django_filters
from .models import Wheel, Category, Advertisement, AdvertisementParameter
from django.db.models import Q


class WheelFilter(django_filters.FilterSet):
    """Фильтр для колес"""
    brand_name = django_filters.CharFilter(field_name='brand_name', lookup_expr='icontains')
    category = django_filters.ModelChoiceFilter(queryset=Category.objects.all())
    season = django_filters.ChoiceFilter(choices=Wheel.SEASON_CHOICES)
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    min_diameter = django_filters.NumberFilter(field_name='diameter', lookup_expr='gte')
    max_diameter = django_filters.NumberFilter(field_name='diameter', lookup_expr='lte')

    class Meta:
        model = Wheel
        fields = ['brand_name', 'category', 'season', 'min_price', 'max_price', 'min_diameter', 'max_diameter']


class AdvertisementFilter(django_filters.FilterSet):
    """Фильтр для объявлений"""
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte', label='Цена от')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte', label='Цена до')
    condition = django_filters.ChoiceFilter(choices=Advertisement.CONDITION_CHOICES, label='Состояние')
    
    manufacturer = django_filters.CharFilter(
        method='filter_by_parameter',
        label='Производитель',
        help_text='Например: Michelin, Bridgestone'
    )
    diameter = django_filters.NumberFilter(
        method='filter_by_parameter',
        label='Диаметр',
        help_text='Например: 16, 17, 18'
    )
    width = django_filters.NumberFilter(
        method='filter_by_parameter',
        label='Ширина',
        help_text='Например: 205, 225, 245'
    )
    bolt_pattern = django_filters.CharFilter(
        method='filter_by_parameter',
        label='Разболтовка',
        help_text='Например: 5x112, 5x120'
    )
    material = django_filters.CharFilter(
        method='filter_by_parameter',
        label='Материал',
        help_text='Например: steel, aluminum'
    )
    
    search = django_filters.CharFilter(
        field_name='title',
        lookup_expr='icontains',
        label='Поиск по названию'
    )

    class Meta:
        model = Advertisement
        fields = ['min_price', 'max_price', 'condition', 'manufacturer', 'diameter', 'width', 'bolt_pattern', 'material', 'search']

    def filter_by_parameter(self, queryset, name, value):
        """Фильтрация по параметрам объявления"""
        if not value:
            return queryset
        
        parameter_mapping = {
            'manufacturer': 'manufacturer',
            'diameter': 'diameter',
            'width': 'width',
            'bolt_pattern': 'bolt_pattern',
            'material': 'material',
        }
        
        parameter_name = parameter_mapping.get(name)
        if not parameter_name:
            return queryset
        
        return queryset.filter(
            parameters__parameter_name=parameter_name,
            parameters__parameter_value__icontains=str(value)
        ).distinct()

    
