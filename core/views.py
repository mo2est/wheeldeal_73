from django.shortcuts import render
from django.conf import settings
from products.models import Wheel, Category
from .models import HeroSlide
from django.db.models import Q
from django.core.paginator import Paginator


def home(request):
    """Главная страница с популярными товарами"""
    featured_wheels = Wheel.objects.filter(is_featured=True)[:8]
    slides = HeroSlide.objects.filter(is_active=True)
    categories = Category.objects.filter(parent=None)[:6]
    latest_reviews = []
    
    context = {
        'featured_wheels': featured_wheels,
        'slides': slides,
        'categories': categories,
        'latest_reviews': latest_reviews,
    }
    return render(request, 'core/home.html', context)


def contacts(request):
    """Страница контактов с картой"""
    context = {
        'YANDEX_MAPS_API_KEY': settings.YANDEX_MAPS_API_KEY,
        'YANDEX_MAPS_DEFAULT_CENTER': settings.YANDEX_MAPS_DEFAULT_CENTER,
        'YANDEX_MAPS_DEFAULT_ZOOM': settings.YANDEX_MAPS_DEFAULT_ZOOM,
    }
    return render(request, 'core/contacts.html', context)



