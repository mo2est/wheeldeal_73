from django.contrib import admin
from django import forms
from django.db import models
from .models import Category, Advertisement, AdvertisementParameter, AdvertisementImage


class Subcategory(Category):
    class Meta:
        proxy = True
        verbose_name = 'Подкатегория'
        verbose_name_plural = 'Подкатегории'
        app_label = 'products'




@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'display_order', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['display_order']
    
    def get_queryset(self, request):
        return super().get_queryset(request).filter(parent__isnull=True)


@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'parent', 'display_order', 'created_at']
    list_filter = ['parent', 'created_at']
    search_fields = ['name', 'parent__name']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['display_order']
    
    def get_queryset(self, request):
        return super().get_queryset(request).filter(parent__isnull=False)




class AdvertisementImageInline(admin.TabularInline):
    model = AdvertisementImage
    extra = 3
    fields = ('image', 'order', 'is_main')
    max_num = 30
    ordering = ['order']
    can_delete = True
    
    class Media:
        js = ('admin/js/advertisement_images.js',)
        css = {
            'all': ('admin/css/advertisement_images.css',)
        }


class AdvertisementForm(forms.ModelForm):
    manufacturer = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('Другой', 'Другой'),
            ('other', 'Другое'),
        ],
        required=False,
        label='Производитель'
    )
    
    manufacturer_other = forms.CharField(
        max_length=100,
        required=False,
        label='Укажите производителя дисков',
        widget=forms.TextInput(attrs={'placeholder': 'Введите название производителя'})
    )
    diameter = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('other', 'Другое'),
        ],
        required=False,
        label='Диаметр (дюймы)'
    )
    
    diameter_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите диаметр дисков',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 23'})
    )
    bolt_pattern = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('other', 'Другое'),
        ],
        required=False,
        label='Разболтовка'
    )
    
    bolt_pattern_other = forms.CharField(
        max_length=20,
        required=False,
        label='Укажите разболтовку',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 5x130'})
    )
    center_bore = forms.ChoiceField(
        choices=[
            ('', '---------'),
            ('54.1', '54.1'),
            ('56.1', '56.1'),
            ('56.6', '56.6'),
            ('57.1', '57.1'),
            ('58.1', '58.1'),
            ('58.5', '58.5'),
            ('60.1', '60.1'),
            ('63.3', '63.3'),
            ('63.4', '63.4'),
            ('64.1', '64.1'),
            ('65.1', '65.1'),
            ('66.1', '66.1'),
            ('66.6', '66.6'),
            ('67.1', '67.1'),
            ('69.1', '69.1'),
            ('70.1', '70.1'),
            ('70.3', '70.3'),
            ('71.1', '71.1'),
            ('71.6', '71.6'),
            ('72.6', '72.6'),
            ('74.1', '74.1'),
            ('77.8', '77.8'),
            ('78.1', '78.1'),
            ('84.1', '84.1'),
            ('93.1', '93.1'),
            ('95.1', '95.1'),
            ('98.5', '98.5'),
            ('100.3', '100.3'),
            ('106.1', '106.1'),
            ('108.0', '108.0'),
            ('110.2', '110.2'),
            ('112.0', '112.0'),
            ('130.0', '130.0'),
            ('other', 'Другое'),
        ],
        required=False,
        label='Диаметр центрального отверстия (мм)'
    )
    
    center_bore_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите диаметр центрального отверстия',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 75.0'})
    )
    offset = forms.ChoiceField(
        choices=[
            ('', '---------'),
            ('-50', '-50'),
            ('-45', '-45'),
            ('-40', '-40'),
            ('-35', '-35'),
            ('-30', '-30'),
            ('-25', '-25'),
            ('-20', '-20'),
            ('-15', '-15'),
            ('-10', '-10'),
            ('-5', '-5'),
            ('0', '0'),
            ('5', '5'),
            ('10', '10'),
            ('15', '15'),
            ('20', '20'),
            ('25', '25'),
            ('30', '30'),
            ('35', '35'),
            ('37', '37'),
            ('40', '40'),
            ('45', '45'),
            ('50', '50'),
            ('55', '55'),
            ('60', '60'),
            ('65', '65'),
            ('70', '70'),
            ('other', 'Другое'),
        ],
        required=False,
        label='Вылет (ET)'
    )
    
    offset_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите вылет',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 75'})
    )
    width = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('other', 'Другое'),
        ],
        required=False,
        label='Ширина (дюймы)'
    )
    
    width_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите ширину дисков',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 13.5'})
    )

    disk_model = forms.CharField(
        max_length=100,
        required=False,
        label='Модель диска',
        widget=forms.TextInput(attrs={'placeholder': 'Например: Rotor, Turbine'})
    )
    
    tire_manufacturer = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('Другой', 'Другой'),
            ('other', 'Другое'),
        ],
        required=False,
        label='Производитель'
    )
    
    tire_manufacturer_other = forms.CharField(
        max_length=100,
        required=False,
        label='Укажите производителя шин',
        widget=forms.TextInput(attrs={'placeholder': 'Введите название производителя'})
    )
    tire_width = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('other', 'Другое'),
        ],
        required=False,
        label='Ширина (мм)'
    )
    
    tire_width_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите ширину шин',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 365'})
    )
    tire_height = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('other', 'Другое'),
        ],
        required=False,
        label='Высота профиля (%)'
    )
    
    tire_height_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите высоту профиля шин',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 90'})
    )
    tire_diameter = forms.ChoiceField(
        choices=[
            ('', '---------'),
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
            ('other', 'Другое'),
        ],
        required=False,
        label='Диаметр (дюймы)'
    )
    
    tire_diameter_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите диаметр шин',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 23'})
    )
    load_index = forms.ChoiceField(
        choices=[
            ('', '---------'),
            ('60', '60 (250 кг)'),
            ('61', '61 (257 кг)'),
            ('62', '62 (265 кг)'),
            ('63', '63 (272 кг)'),
            ('64', '64 (280 кг)'),
            ('65', '65 (290 кг)'),
            ('66', '66 (300 кг)'),
            ('67', '67 (307 кг)'),
            ('68', '68 (315 кг)'),
            ('69', '69 (325 кг)'),
            ('70', '70 (335 кг)'),
            ('71', '71 (345 кг)'),
            ('72', '72 (355 кг)'),
            ('73', '73 (365 кг)'),
            ('74', '74 (375 кг)'),
            ('75', '75 (387 кг)'),
            ('76', '76 (400 кг)'),
            ('77', '77 (412 кг)'),
            ('78', '78 (425 кг)'),
            ('79', '79 (437 кг)'),
            ('80', '80 (450 кг)'),
            ('81', '81 (462 кг)'),
            ('82', '82 (475 кг)'),
            ('83', '83 (487 кг)'),
            ('84', '84 (500 кг)'),
            ('85', '85 (515 кг)'),
            ('86', '86 (530 кг)'),
            ('87', '87 (545 кг)'),
            ('88', '88 (560 кг)'),
            ('89', '89 (580 кг)'),
            ('90', '90 (600 кг)'),
            ('91', '91 (615 кг)'),
            ('92', '92 (630 кг)'),
            ('93', '93 (650 кг)'),
            ('94', '94 (670 кг)'),
            ('95', '95 (690 кг)'),
            ('96', '96 (710 кг)'),
            ('97', '97 (730 кг)'),
            ('98', '98 (750 кг)'),
            ('99', '99 (775 кг)'),
            ('100', '100 (800 кг)'),
            ('101', '101 (825 кг)'),
            ('102', '102 (850 кг)'),
            ('103', '103 (875 кг)'),
            ('104', '104 (900 кг)'),
            ('105', '105 (925 кг)'),
            ('106', '106 (950 кг)'),
            ('107', '107 (975 кг)'),
            ('108', '108 (1000 кг)'),
            ('109', '109 (1030 кг)'),
            ('110', '110 (1060 кг)'),
            ('111', '111 (1090 кг)'),
            ('112', '112 (1120 кг)'),
            ('113', '113 (1150 кг)'),
            ('114', '114 (1180 кг)'),
            ('115', '115 (1215 кг)'),
            ('116', '116 (1250 кг)'),
            ('117', '117 (1285 кг)'),
            ('118', '118 (1320 кг)'),
            ('119', '119 (1360 кг)'),
            ('120', '120 (1400 кг)'),
            ('other', 'Другое'),
        ],
        required=False,
        label='Индекс нагрузки'
    )
    
    load_index_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите индекс нагрузки',
        widget=forms.TextInput(attrs={'placeholder': 'Например: 125'})
    )
    speed_index = forms.ChoiceField(
        choices=[
            ('', '---------'),
            ('A1', 'A1 (5 км/ч)'),
            ('A2', 'A2 (10 км/ч)'),
            ('A3', 'A3 (15 км/ч)'),
            ('A4', 'A4 (20 км/ч)'),
            ('A5', 'A5 (25 км/ч)'),
            ('A6', 'A6 (30 км/ч)'),
            ('A7', 'A7 (35 км/ч)'),
            ('A8', 'A8 (40 км/ч)'),
            ('B', 'B (50 км/ч)'),
            ('C', 'C (60 км/ч)'),
            ('D', 'D (65 км/ч)'),
            ('E', 'E (70 км/ч)'),
            ('F', 'F (80 км/ч)'),
            ('G', 'G (90 км/ч)'),
            ('J', 'J (100 км/ч)'),
            ('K', 'K (110 км/ч)'),
            ('L', 'L (120 км/ч)'),
            ('M', 'M (130 км/ч)'),
            ('N', 'N (140 км/ч)'),
            ('P', 'P (150 км/ч)'),
            ('Q', 'Q (160 км/ч)'),
            ('R', 'R (170 км/ч)'),
            ('S', 'S (180 км/ч)'),
            ('T', 'T (190 км/ч)'),
            ('U', 'U (200 км/ч)'),
            ('H', 'H (210 км/ч)'),
            ('V', 'V (240 км/ч)'),
            ('W', 'W (270 км/ч)'),
            ('Y', 'Y (300 км/ч)'),
            ('ZR', 'ZR (>240 км/ч)'),
            ('other', 'Другое'),
        ],
        required=False,
        label='Индекс скорости'
    )
    
    speed_index_other = forms.CharField(
        max_length=10,
        required=False,
        label='Укажите индекс скорости',
        widget=forms.TextInput(attrs={'placeholder': 'Например: Y'})
    )
    season = forms.ChoiceField(
        choices=[
            ('', '---------'),
            ('summer', 'Летние'),
            ('winter', 'Зимние'),
            ('all_season', 'Всесезонные'),
            ('other', 'Другое'),
        ],
        required=False,
        label='Сезонность'
    )
    
    season_other = forms.CharField(
        max_length=50,
        required=False,
        label='Укажите сезонность',
        widget=forms.TextInput(attrs={'placeholder': 'Например: Универсальные'})
    )
    brand = forms.CharField(max_length=100, required=False, label='Бренд')
    model = forms.CharField(max_length=100, required=False, label='Модель')
    
    class Meta:
        model = Advertisement
        fields = '__all__'
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        from .models import Category
        self.fields['category'].queryset = Category.objects.filter(parent__isnull=True)
        
        self.fields['subcategory'].queryset = Category.objects.filter(parent__isnull=False)
        
        if self.instance and getattr(self.instance, 'subcategory_id', None):
            self.fields['subcategory'].initial = self.instance.subcategory_id
        
        self.fields['category'].widget.attrs.update({
            'onchange': 'toggleParameterFields(); updateSubcategories()'
        })
        
        disk_fields = ['manufacturer', 'disk_model', 'diameter', 'bolt_pattern', 'center_bore', 'offset', 'width']
        tire_fields = ['tire_manufacturer', 'tire_width', 'tire_height', 'tire_diameter', 'load_index', 'speed_index', 'season', 'brand', 'model']
        
        for field in disk_fields:
            if field in self.fields:
                self.fields[field].widget.attrs.update({'class': 'disk-parameter'})
        
        for field in tire_fields:
            if field in self.fields:
                self.fields[field].widget.attrs.update({'class': 'tire-parameter'})

        def extend_choices_with_saved(field_name: str, param_key: str):
            if field_name not in self.fields:
                return
            select_field = self.fields[field_name]
            base_choices = list(select_field.choices)
            empty_opts = [c for c in base_choices if str(c[0]) == '']
            other_opts = [c for c in base_choices if str(c[0]) == 'other']
            regular_opts = [c for c in base_choices if str(c[0]) not in {'', 'other'}]

            existing_map = {str(v): str(lbl) for v, lbl in regular_opts}
            existing_values = set(existing_map.keys()) | {str(v) for v, _ in other_opts}

            saved_values_qs = self._meta.model.parameters.rel.related_model.objects.filter(
                parameter_name=param_key
            ).values_list('parameter_value', flat=True).distinct()
            saved_values = {str(v) for v in saved_values_qs if str(v).strip()}

            combined_values = {v for v in existing_map.keys()} | saved_values
            sorted_values = sorted(combined_values, key=lambda s: s.lower())
            sorted_opts = [(v, existing_map.get(v, v)) for v in sorted_values]

            new_choices = []
            new_choices.extend(empty_opts)
            new_choices.extend(sorted_opts)
            new_choices.extend(other_opts)
            select_field.choices = new_choices

        extend_choices_with_saved('manufacturer', 'manufacturer')
        extend_choices_with_saved('tire_manufacturer', 'tire_manufacturer')

        if self.instance and getattr(self.instance, 'pk', None):
            params_qs = self.instance.parameters.all()
            param_map = {p.parameter_name: p.parameter_value for p in params_qs}

            def set_choice_or_other(field_name: str, other_field_name: str):
                """Если значение есть и оно не в choices — ставим select='other' и кладем значение в *_other"""
                if field_name not in self.fields:
                    return
                value = param_map.get(field_name)
                if value is None:
                    return
                select_field = self.fields[field_name]
                choice_values = {str(c[0]) for c in getattr(select_field, 'choices', [])}
                if value in choice_values:
                    select_field.initial = value
                else:
                    if 'other' in choice_values:
                        select_field.initial = 'other'
                        if other_field_name in self.fields:
                            self.fields[other_field_name].initial = value
                    else:
                        select_field.choices = list(select_field.choices) + [(value, value)]
                        select_field.initial = value

            set_choice_or_other('manufacturer', 'manufacturer_other')
            set_choice_or_other('diameter', 'diameter_other')
            set_choice_or_other('bolt_pattern', 'bolt_pattern_other')
            set_choice_or_other('center_bore', 'center_bore_other')
            set_choice_or_other('offset', 'offset_other')
            set_choice_or_other('width', 'width_other')

            if 'model' in param_map and 'disk_model' in self.fields:
                self.fields['disk_model'].initial = param_map.get('model')

            set_choice_or_other('tire_manufacturer', 'tire_manufacturer_other')
            set_choice_or_other('tire_width', 'tire_width_other')
            set_choice_or_other('tire_height', 'tire_height_other')
            set_choice_or_other('tire_diameter', 'tire_diameter_other')
            set_choice_or_other('load_index', 'load_index_other')
            set_choice_or_other('speed_index', 'speed_index_other')
            set_choice_or_other('season', 'season_other')
            if 'brand' in self.fields and 'brand' in param_map:
                self.fields['brand'].initial = param_map.get('brand')
            if 'model' in self.fields and 'model' in param_map:
                self.fields['model'].initial = param_map.get('model')
    
    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        subcategory = cleaned_data.get('subcategory')
        
        if category:
            if category.name.lower() in ['диски', 'diski']:
                required_fields = ['manufacturer', 'diameter', 'bolt_pattern', 'width']
                for field in required_fields:
                    if not cleaned_data.get(field):
                        self.add_error(field, 'Это поле обязательно для дисков')
            
            elif category.name.lower() in ['шины', 'shiny']:
                required_fields = ['tire_manufacturer', 'tire_width', 'tire_height', 'tire_diameter', 'season', 'brand']
                for field in required_fields:
                    if not cleaned_data.get(field):
                        self.add_error(field, 'Это поле обязательно для шин')
        
        return cleaned_data


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    form = AdvertisementForm
    list_display = ['title', 'category', 'subcategory', 'price', 'condition', 'status', 'created_at']
    list_filter = ['category', 'subcategory', 'condition', 'status', 'created_at']
    search_fields = ['title', 'description', 'contact_name', 'contact_phone']
    list_editable = ['status']
    inlines = [AdvertisementImageInline]
    
    class Media:
        js = ('admin/js/advertisement_form.js', 'admin/js/advertisement_images.js')
    
    fieldsets = (
        ('Категория и подкатегория', {
            'fields': ('category', 'subcategory'),
            'description': 'Сначала выберите категорию и подкатегорию товара'
        }),
        ('Основная информация', {
            'fields': ('title', 'description', 'price', 'price_for_quantity', 'condition', 'status')
        }),
        ('Параметры дисков', {
            'fields': ('manufacturer', 'manufacturer_other', 'disk_model', 'diameter', 'diameter_other', 'bolt_pattern', 'bolt_pattern_other', 'center_bore', 'center_bore_other', 'offset', 'offset_other', 'width', 'width_other'),
            'classes': ('collapse',),
            'description': 'Заполните эти поля, если объявление относится к дискам'
        }),
        ('Параметры шин', {
            'fields': ('tire_manufacturer', 'tire_manufacturer_other', 'tire_width', 'tire_width_other', 'tire_height', 'tire_height_other', 'tire_diameter', 'tire_diameter_other', 'load_index', 'load_index_other', 'speed_index', 'speed_index_other', 'season', 'season_other', 'brand', 'model'),
            'classes': ('collapse',),
            'description': 'Заполните эти поля, если объявление относится к шинам'
        }),
        ('Контактная информация', {
            'fields': ('contact_name', 'contact_phone', 'contact_email')
        }),
    )
    
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        
        category = obj.category
        if category:
            if category.name.lower() in ['диски', 'diski']:
                def get_value_or_other(field_name, other_field_name):
                    value = form.cleaned_data.get(field_name)
                    if value == 'other':
                        return form.cleaned_data.get(other_field_name, '')
                    return value
                
                disk_params = {
                    'manufacturer': get_value_or_other('manufacturer', 'manufacturer_other'),
                    'diameter': get_value_or_other('diameter', 'diameter_other'),
                    'bolt_pattern': get_value_or_other('bolt_pattern', 'bolt_pattern_other'),
                    'center_bore': get_value_or_other('center_bore', 'center_bore_other'),
                    'offset': get_value_or_other('offset', 'offset_other'),
                    'width': get_value_or_other('width', 'width_other'),
                    'model': form.cleaned_data.get('disk_model'),
                }
                
                obj.parameters.all().delete()
                
                for param_name, param_value in disk_params.items():
                    if param_value:
                        AdvertisementParameter.objects.create(
                            advertisement=obj,
                            parameter_name=param_name,
                            parameter_value=str(param_value)
                        )
            
            elif category.name.lower() in ['шины', 'shiny']:
                tire_params = {
                    'tire_manufacturer': get_value_or_other('tire_manufacturer', 'tire_manufacturer_other'),
                    'tire_width': get_value_or_other('tire_width', 'tire_width_other'),
                    'tire_height': get_value_or_other('tire_height', 'tire_height_other'),
                    'tire_diameter': get_value_or_other('tire_diameter', 'tire_diameter_other'),
                    'load_index': get_value_or_other('load_index', 'load_index_other'),
                    'speed_index': get_value_or_other('speed_index', 'speed_index_other'),
                    'season': get_value_or_other('season', 'season_other'),
                    'brand': form.cleaned_data.get('brand'),
                    'model': form.cleaned_data.get('model'),
                }
                
                obj.parameters.all().delete()
                
                for param_name, param_value in tire_params.items():
                    if param_value:
                        AdvertisementParameter.objects.create(
                            advertisement=obj,
                            parameter_name=param_name,
                            parameter_value=str(param_value)
                        )




 
