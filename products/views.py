from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q, Exists, OuterRef, Value, BooleanField
from django_filters.views import FilterView
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Wheel, Brand, Category, Advertisement, AdvertisementImage, Favorites
from .filters import WheelFilter, AdvertisementFilter

from django.contrib import messages
from django.contrib.auth.decorators import login_required

ADMIN_CHOICES = {
    'manufacturer': [
        ('BBS', 'BBS'),
        ('OZ Racing', 'OZ Racing'),
        ('Enkei', 'Enkei'),
        ('Ronal', 'Ronal'),
        ('Audi', 'Audi'),
        ('BMW', 'BMW'),
        ('Mercedes', 'Mercedes'),
        ('Volkswagen', 'Volkswagen'),
        ('Toyota', 'Toyota'),
        ('Honda', 'Honda'),
        ('Nissan', 'Nissan'),
        ('Hyundai', 'Hyundai'),
        ('Kia', 'Kia'),
        ('Ford', 'Ford'),
        ('Chevrolet', 'Chevrolet'),
        ('Renault', 'Renault'),
        ('Peugeot', 'Peugeot'),
        ('Citroen', 'Citroen'),
        ('Skoda', 'Skoda'),
        ('Seat', 'Seat'),
        ('Fiat', 'Fiat'),
        ('Alfa Romeo', 'Alfa Romeo'),
        ('Lada', 'Lada'),
        ('UAZ', 'UAZ'),
        ('GAZ', 'GAZ'),
    ],
    'tire_manufacturer': [
        ('Michelin', 'Michelin'),
        ('Bridgestone', 'Bridgestone'),
        ('Continental', 'Continental'),
        ('Goodyear', 'Goodyear'),
        ('Pirelli', 'Pirelli'),
        ('Dunlop', 'Dunlop'),
        ('Yokohama', 'Yokohama'),
        ('Hankook', 'Hankook'),
        ('Kumho', 'Kumho'),
        ('Nokian', 'Nokian'),
        ('Toyo', 'Toyo'),
        ('Falken', 'Falken'),
        ('BFGoodrich', 'BFGoodrich'),
        ('Cooper', 'Cooper'),
        ('General', 'General'),
        ('Maxxis', 'Maxxis'),
        ('Gislaved', 'Gislaved'),
        ('Vredestein', 'Vredestein'),
        ('Uniroyal', 'Uniroyal'),
        ('Barum', 'Barum'),
        ('Sava', 'Sava'),
        ('Kleber', 'Kleber'),
        ('Fulda', 'Fulda'),
        ('Debica', 'Debica'),
        ('Kormoran', 'Kormoran'),
        ('Laufenn', 'Laufenn'),
        ('Nexen', 'Nexen'),
        ('Triangle', 'Triangle'),
        ('Linglong', 'Linglong'),
    ],
    'diameter': [
        ('13', '13'),
        ('14', '14'),
        ('15', '15'),
        ('16', '16'),
        ('17', '17'),
        ('18', '18'),
        ('19', '19'),
        ('20', '20'),
        ('21', '21'),
        ('22', '22'),
    ],
    'width_disk': [
        ('4.0', '4.0'),
        ('4.5', '4.5'),
        ('5.0', '5.0'),
        ('5.5', '5.5'),
        ('6.0', '6.0'),
        ('6.5', '6.5'),
        ('7.0', '7.0'),
        ('7.5', '7.5'),
        ('8.0', '8.0'),
        ('8.5', '8.5'),
        ('9.0', '9.0'),
        ('9.5', '9.5'),
        ('10.0', '10.0'),
        ('10.5', '10.5'),
        ('11.0', '11.0'),
        ('11.5', '11.5'),
        ('12.0', '12.0'),
    ],
    'width_tire': [
        ('125', '125'),
        ('135', '135'),
        ('145', '145'),
        ('155', '155'),
        ('165', '165'),
        ('175', '175'),
        ('185', '185'),
        ('195', '195'),
        ('205', '205'),
        ('215', '215'),
        ('225', '225'),
        ('235', '235'),
        ('245', '245'),
        ('255', '255'),
        ('265', '265'),
        ('275', '275'),
        ('285', '285'),
        ('295', '295'),
        ('305', '305'),
        ('315', '315'),
        ('325', '325'),
        ('335', '335'),
        ('345', '345'),
        ('355', '355'),
    ],
    'tire_height': [
        ('25', '25'),
        ('30', '30'),
        ('35', '35'),
        ('40', '40'),
        ('45', '45'),
        ('50', '50'),
        ('55', '55'),
        ('60', '60'),
        ('65', '65'),
        ('70', '70'),
        ('75', '75'),
        ('80', '80'),
        ('85', '85'),
    ],
    'tire_diameter': [
        ('13', '13'),
        ('14', '14'),
        ('15', '15'),
        ('16', '16'),
        ('17', '17'),
        ('18', '18'),
        ('19', '19'),
        ('20', '20'),
        ('21', '21'),
        ('22', '22'),
    ],
    'load_index': [
        ('60', '60'),
        ('65', '65'),
        ('70', '70'),
        ('75', '75'),
        ('80', '80'),
        ('85', '85'),
        ('90', '90'),
        ('95', '95'),
        ('100', '100'),
        ('105', '105'),
        ('110', '110'),
        ('115', '115'),
        ('120', '120'),
        ('125', '125'),
        ('130', '130'),
        ('135', '135'),
        ('140', '140'),
        ('145', '145'),
        ('150', '150'),
    ],
    'speed_index': [
        ('J', 'J'),
        ('K', 'K'),
        ('L', 'L'),
        ('M', 'M'),
        ('N', 'N'),
        ('P', 'P'),
        ('Q', 'Q'),
        ('R', 'R'),
        ('S', 'S'),
        ('T', 'T'),
        ('U', 'U'),
        ('H', 'H'),
        ('V', 'V'),
        ('W', 'W'),
        ('Y', 'Y'),
        ('Z', 'Z'),
    ],
    'season': [
        ('summer', 'Летние'),
        ('winter', 'Зимние'),
        ('all_season', 'Всесезонные'),
    ],
    'bolt_pattern': [
        ('4x98', '4x98'),
        ('4x100', '4x100'),
        ('4x108', '4x108'),
        ('4x114.3', '4x114.3'),
        ('5x98', '5x98'),
        ('5x100', '5x100'),
        ('5x108', '5x108'),
        ('5x110', '5x110'),
        ('5x112', '5x112'),
        ('5x114.3', '5x114.3'),
        ('5x115', '5x115'),
        ('5x120', '5x120'),
        ('5x127', '5x127'),
        ('5x130', '5x130'),
        ('5x135', '5x135'),
        ('5x139.7', '5x139.7'),
        ('6x114.3', '6x114.3'),
        ('6x120', '6x120'),
        ('6x130', '6x130'),
        ('6x135', '6x135'),
        ('6x139.7', '6x139.7'),
        ('8x165.1', '8x165.1'),
        ('8x170', '8x170'),
    ],
    'material': [
        ('alloy', 'Легкосплавные'),
        ('steel', 'Стальные'),
        ('forged', 'Кованые'),
    ],
}


class WheelListView(FilterView):
    """Список всех колес с фильтрацией"""
    model = Wheel
    template_name = 'products/wheel_list.html'
    context_object_name = 'wheels'
    paginate_by = 12
    filterset_class = WheelFilter

    def get_queryset(self):
        return Wheel.objects.filter(is_available=True).select_related('category')


def wheel_detail(request, slug):
    """Детальная страница колеса"""
    wheel = get_object_or_404(Wheel, slug=slug, is_available=True)
    reviews = []
    
    similar_wheels = Wheel.objects.filter(
        brand=wheel.brand,
        is_available=True
    ).exclude(id=wheel.id)[:4]
    
    review_form = None

    context = {
        'wheel': wheel,
        'reviews': reviews,
        'similar_wheels': similar_wheels,
        'review_form': review_form,
    }
    return render(request, 'products/wheel_detail.html', context)






def category_detail(request, slug):
    """Детальная страница категории"""
    category = get_object_or_404(Category, slug=slug)
    
    advertisements = None
    ads_paginator = None
    ads_page_obj = None
    filter_form = None
    from .models import Advertisement
    
    if category.parent:
        advertisements = Advertisement.objects.filter(
            subcategory=category,
            status='active'
        ).order_by('-created_at')
        
        if not advertisements.exists():
            advertisements = Advertisement.objects.filter(
                category=category,
                status='active'
            ).order_by('-created_at')
    else:
        advertisements = Advertisement.objects.filter(
            category=category,
            status='active'
        ).order_by('-created_at')
        
    parameter_options = {}
    if advertisements is not None:
        def get_combined_choices(admin_choices_key, param_name):
            base_choices = [choice[0] for choice in ADMIN_CHOICES.get(admin_choices_key, [])]
            
            saved_values_qs = advertisements.filter(
                parameters__parameter_name=param_name
            ).values_list('parameters__parameter_value', flat=True).distinct()
            saved_values = [str(v) for v in saved_values_qs if v is not None and str(v).strip()]
            
            combined = list(set(base_choices + saved_values))
            return sorted(combined, key=lambda x: x.lower())
        
        if category.parent and category.parent.name == 'Шины':
            parameter_options['manufacturer'] = get_combined_choices('tire_manufacturer', 'tire_manufacturer')
            parameter_options['width'] = get_combined_choices('width_tire', 'tire_width')
            parameter_options['height'] = get_combined_choices('tire_height', 'tire_height')
            parameter_options['diameter'] = get_combined_choices('tire_diameter', 'tire_diameter')
            parameter_options['load_index'] = get_combined_choices('load_index', 'load_index')
            parameter_options['speed_index'] = get_combined_choices('speed_index', 'speed_index')
        elif category.parent and category.parent.name == 'Диски':
            parameter_options['manufacturer'] = get_combined_choices('manufacturer', 'manufacturer')
            parameter_options['diameter'] = get_combined_choices('diameter', 'diameter')
            parameter_options['width'] = get_combined_choices('width_disk', 'width')
            parameter_options['bolt_pattern'] = get_combined_choices('bolt_pattern', 'bolt_pattern')
            parameter_options['material'] = get_combined_choices('material', 'material')
        else:
            param_names = ['manufacturer', 'diameter', 'width', 'bolt_pattern', 'material']
            for name in param_names:
                values_qs = advertisements.filter(
                    parameters__parameter_name=name
                ).values_list('parameters__parameter_value', flat=True)
                unique_values = sorted(set(str(v) for v in values_qs if v is not None))
                parameter_options[name] = unique_values

    if category.parent and category.slug != 'drugoe' and advertisements is not None:
        search = request.GET.get('search')
        if search:
            advertisements = advertisements.filter(title__icontains=search)
        
        min_price = request.GET.get('min_price')
        if min_price:
            try:
                advertisements = advertisements.filter(price__gte=float(min_price))
            except (ValueError, TypeError):
                pass
        
        max_price = request.GET.get('max_price')
        if max_price:
            try:
                advertisements = advertisements.filter(price__lte=float(max_price))
            except (ValueError, TypeError):
                pass
        
        condition = request.GET.get('condition')
        if condition:
            advertisements = advertisements.filter(condition=condition)
        
        def resolve_param(select_key: str, other_key: str, legacy_key: str | None = None):
            select_val = request.GET.get(select_key)
            other_val = request.GET.get(other_key)
            if select_val == '__other__':
                return other_val
            if select_val:
                return select_val
            if legacy_key:
                return request.GET.get(legacy_key)
            return None

        manufacturer = resolve_param('manufacturer_select', 'manufacturer_other', 'manufacturer')
        if manufacturer:
            if category.parent and category.parent.name == 'Шины':
                param_name = 'tire_manufacturer'
            else:
                param_name = 'manufacturer'
            advertisements = advertisements.filter(
                parameters__parameter_name=param_name,
                parameters__parameter_value__icontains=manufacturer
            ).distinct()
        
        if category.parent and category.parent.name == 'Шины':
            width = resolve_param('width_select', 'width_other', 'width')
            if width:
                advertisements = advertisements.filter(
                    parameters__parameter_name='tire_width',
                    parameters__parameter_value__icontains=str(width)
                ).distinct()
            
            height = resolve_param('height_select', 'height_other', 'height')
            if height:
                advertisements = advertisements.filter(
                    parameters__parameter_name='tire_height',
                    parameters__parameter_value__icontains=str(height)
                ).distinct()
            
            diameter = resolve_param('diameter_select', 'diameter_other', 'diameter')
            if diameter:
                advertisements = advertisements.filter(
                    parameters__parameter_name='tire_diameter',
                    parameters__parameter_value__icontains=str(diameter)
                ).distinct()
            
            load_index = resolve_param('load_index_select', 'load_index_other', 'load_index')
            if load_index:
                advertisements = advertisements.filter(
                    parameters__parameter_name='load_index',
                    parameters__parameter_value__icontains=str(load_index)
                ).distinct()
            
            speed_index = resolve_param('speed_index_select', 'speed_index_other', 'speed_index')
            if speed_index:
                advertisements = advertisements.filter(
                    parameters__parameter_name='speed_index',
                    parameters__parameter_value__icontains=str(speed_index)
                ).distinct()
            
        
        elif category.parent and category.parent.name == 'Диски':
            diameter = resolve_param('diameter_select', 'diameter_other', 'diameter')
            if diameter:
                advertisements = advertisements.filter(
                    parameters__parameter_name='diameter',
                    parameters__parameter_value__icontains=str(diameter)
                ).distinct()
            
            width = resolve_param('width_select', 'width_other', 'width')
            if width:
                advertisements = advertisements.filter(
                    parameters__parameter_name='width',
                    parameters__parameter_value__icontains=str(width)
                ).distinct()
            
            bolt_pattern = resolve_param('bolt_pattern_select', 'bolt_pattern_other', 'bolt_pattern')
            if bolt_pattern:
                advertisements = advertisements.filter(
                    parameters__parameter_name='bolt_pattern',
                    parameters__parameter_value__icontains=bolt_pattern
                ).distinct()
            
            if category.slug != 'kovanye-diski' and category.slug != 'litye-diski':
                material = resolve_param('material_select', 'material_other', 'material')
                if material:
                    material_mapping = {
                        'Легкосплавные': 'alloy',
                        'Стальные': 'steel', 
                        'Кованые': 'forged'
                    }
                    search_material = material_mapping.get(material, material)
                    advertisements = advertisements.filter(
                        parameters__parameter_name='material',
                        parameters__parameter_value__icontains=search_material
                    ).distinct()
        
        filter_form = None
    else:
        filter_form = None
    
    if advertisements is not None:
        if request.user.is_authenticated:
            advertisements = advertisements.annotate(
                is_favorite=Exists(
                    Favorites.objects.filter(
                        user=request.user,
                        advertisement=OuterRef('pk')
                    )
                )
            )
        else:
            advertisements = advertisements.annotate(
                is_favorite=Value(False, output_field=BooleanField())
            )
        
        ads_paginator = Paginator(advertisements, 12)
        ads_page_number = request.GET.get('ads_page')
        ads_page_obj = ads_paginator.get_page(ads_page_number)
    
    context = {
        'category': category,
        'advertisements': advertisements,
        'ads_page_obj': ads_page_obj,
        'filter_form': filter_form,
        'parameter_options': parameter_options,
    }
    return render(request, 'products/category_detail.html', context)


def category_subcategories(request, slug):
    """Страница подкатегорий"""
    category = get_object_or_404(Category, slug=slug)
    subcategories = category.get_subcategories()
    
    context = {
        'category': category,
        'subcategories': subcategories,
    }
    return render(request, 'products/category_subcategories.html', context)


@csrf_exempt
def get_subcategories_json(request, category_id):
    """API для получения подкатегорий в JSON формате"""
    try:
        category = get_object_or_404(Category, id=category_id)
        subcategories = category.get_subcategories()
        
        data = {
            'subcategories': [
                {
                    'id': sub.id,
                    'name': sub.name,
                    'slug': sub.slug
                }
                for sub in subcategories
            ]
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


def advertisement_detail(request, pk):
    """Детальная страница объявления с галереей изображений"""
    advertisement = get_object_or_404(Advertisement, pk=pk)
    images = advertisement.all_images
    
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorites.objects.filter(
            user=request.user,
            advertisement=advertisement
        ).exists()
    
    parameters = {}
    for param in advertisement.parameters.all():
        parameters[param.parameter_name] = param.parameter_value
    
    context = {
        'advertisement': advertisement,
        'images': images,
        'parameters': parameters,
        'is_favorite': is_favorite,
    }
    return render(request, 'products/advertisement_detail.html', context)


@login_required
def toggle_favorite(request, advertisement_id):
    """Добавить/удалить объявление из избранного"""
    if request.method == 'POST':
        advertisement = get_object_or_404(Advertisement, id=advertisement_id)
        
        favorite, created = Favorites.objects.get_or_create(
            user=request.user,
            advertisement=advertisement
        )
        
        if not created:
            favorite.delete()
            is_favorite = False
        else:
            is_favorite = True
        
        return JsonResponse({
            'success': True,
            'is_favorite': is_favorite,
            'message': f'Объявление "{advertisement.title}" добавлено в избранное' if is_favorite else f'Объявление "{advertisement.title}" удалено из избранного'
        })
    
    return JsonResponse({'success': False, 'message': 'Неверный метод запроса'})


@login_required
def favorites_list(request):
    """Список избранных объявлений пользователя"""
    favorites = Favorites.objects.filter(user=request.user).select_related('advertisement')
    
    paginator = Paginator(favorites, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'favorites': page_obj,
    }
    return render(request, 'products/favorites_list.html', context)

