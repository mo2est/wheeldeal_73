from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator, MaxValueValidator, FileExtensionValidator
from django.core.exceptions import ValidationError
import os
from django.conf import settings


class Brand(models.Model):
    """Модель бренда"""
    name = models.CharField(max_length=100, verbose_name='Название бренда')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='URL')
    description = models.TextField(blank=True, verbose_name='Описание')
    logo = models.ImageField(
        upload_to='brands/logos/', 
        blank=True, 
        null=True, 
        verbose_name='Логотип',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif', 'webp', 'svg'])]
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Бренд'
        verbose_name_plural = 'Бренды'
        ordering = ['name']

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        """Получить URL бренда"""
        return reverse('products:brand_detail', kwargs={'slug': self.slug})


class Category(models.Model):
    """Модель категории колес"""
    name = models.CharField(max_length=100, verbose_name='Название категории')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='URL')
    description = models.TextField(blank=True, verbose_name='Описание')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, verbose_name='Родительская категория')
    display_order = models.PositiveIntegerField(default=0, verbose_name='Порядок отображения')
    image = models.ImageField(
        upload_to='categories/', 
        blank=True, 
        null=True, 
        verbose_name='Изображение',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif', 'webp', 'svg'])]
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['display_order', 'name']
        app_label = 'products'

    def __str__(self):
        return self.name
    
    def get_subcategories(self):
        """Получить подкатегории"""
        return Category.objects.filter(parent=self)
    
    def is_parent(self):
        """Проверить, является ли категория родительской"""
        return self.get_subcategories().exists()
    
    def get_absolute_url(self):
        """Получить URL категории"""
        if self.is_parent():
            return reverse('products:category_subcategories', kwargs={'slug': self.slug})
        else:
            return reverse('products:category_detail', kwargs={'slug': self.slug})


class Wheel(models.Model):
    """Модель колеса"""
    SEASON_CHOICES = [
        ('summer', 'Летние'),
        ('winter', 'Зимние'),
        ('all_season', 'Всесезонные'),
    ]

    name = models.CharField(max_length=200, verbose_name='Название')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='URL')
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name='Бренд', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    
    width = models.PositiveIntegerField(verbose_name='Ширина (мм)')
    height = models.PositiveIntegerField(verbose_name='Высота профиля (%)')
    diameter = models.PositiveIntegerField(verbose_name='Диаметр (дюймы)')
    load_index = models.PositiveIntegerField(verbose_name='Индекс нагрузки')
    speed_index = models.CharField(max_length=2, verbose_name='Индекс скорости')
    season = models.CharField(max_length=20, choices=SEASON_CHOICES, verbose_name='Сезонность')
    
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    stock = models.PositiveIntegerField(default=0, verbose_name='Остаток на складе')
    is_available = models.BooleanField(default=True, verbose_name='Доступно')
    is_featured = models.BooleanField(default=False, verbose_name='Рекомендуемый')
    
    description = models.TextField(verbose_name='Описание')
    short_description = models.CharField(max_length=300, verbose_name='Краткое описание')
    main_image = models.ImageField(
        upload_to='wheels/', 
        verbose_name='Основное изображение',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif', 'webp', 'svg'])]
    )
    demo_video = models.FileField(
        upload_to='wheels/videos/', 
        blank=True, 
        null=True, 
        verbose_name='Демонстрационное видео',
        validators=[FileExtensionValidator(allowed_extensions=['mp4', 'avi', 'mov', 'wmv', 'flv', 'webm'])]
    )
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Колесо'
        verbose_name_plural = 'Колеса'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand.name} {self.name} {self.width}/{self.height}R{self.diameter}"

    def get_absolute_url(self):
        return reverse('products:wheel_detail', kwargs={'slug': self.slug})

    @property
    def size_display(self):
        return f"{self.width}/{self.height}R{self.diameter}"

    @property
    def full_name(self):
        return f"{self.brand.name} {self.name} {self.size_display}"


class Advertisement(models.Model):
    """Модель объявлений"""
    CONDITION_CHOICES = [
        ('new', 'Новое'),
        ('used', 'Б/у'),
        ('refurbished', 'Восстановленное'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Активное'),
        ('inactive', 'Неактивное'),
        ('sold', 'Продано'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    price_for_quantity = models.PositiveIntegerField(default=1, verbose_name='Цена за количество')
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, verbose_name='Состояние')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name='Статус')
    
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    subcategory = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategory_ads', null=True, blank=True, verbose_name='Подкатегория')
    
    contact_name = models.CharField(max_length=100, verbose_name='Имя контакта')
    contact_phone = models.CharField(max_length=20, verbose_name='Телефон')
    contact_email = models.EmailField(blank=True, verbose_name='Email')
    
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    class Meta:
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'
        ordering = ['-created_at']
        app_label = 'products'
    
    def __str__(self):
        return self.title
    
    @property
    def main_image(self):
        """Возвращает главное изображение объявления"""
        main_img = self.images.filter(is_main=True).first()
        if main_img:
            return main_img.image
        first_img = self.images.first()
        if first_img:
            return first_img.image
        return None
    
    @property
    def all_images(self):
        """Возвращает все изображения объявления в правильном порядке"""
        return self.images.all()


class AdvertisementParameter(models.Model):
    """Параметры объявлений для разных категорий"""
    advertisement = models.ForeignKey(Advertisement, on_delete=models.CASCADE, related_name='parameters', verbose_name='Объявление')
    parameter_name = models.CharField(max_length=100, verbose_name='Название параметра')
    parameter_value = models.CharField(max_length=200, verbose_name='Значение параметра')
    
    class Meta:
        verbose_name = 'Параметр объявления'
        verbose_name_plural = 'Параметры объявлений'
        app_label = 'products'
    
    def __str__(self):
        return f"{self.parameter_name}: {self.parameter_value}"


class AdvertisementImage(models.Model):
    """Изображения объявлений с возможностью упорядочивания"""
    advertisement = models.ForeignKey(Advertisement, on_delete=models.CASCADE, related_name='images', verbose_name='Объявление')
    image = models.ImageField(upload_to='advertisements/images/', verbose_name='Изображение')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок')
    is_main = models.BooleanField(default=False, verbose_name='Главное изображение')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Изображение объявления'
        verbose_name_plural = 'Изображения объявлений'
        ordering = ['order', 'created_at']
        app_label = 'products'
    
    def __str__(self):
        return f"{self.advertisement.title} - Изображение {self.order}"


class Favorites(models.Model):
    """Модель избранных объявлений"""
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, verbose_name='Пользователь')
    advertisement = models.ForeignKey(Advertisement, on_delete=models.CASCADE, verbose_name='Объявление')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    
    class Meta:
        verbose_name = 'Избранное'
        verbose_name_plural = 'Избранное'
        unique_together = ('user', 'advertisement')
        app_label = 'products'
    
    def __str__(self):
        return f"{self.user.username} - {self.advertisement.title}"


