from django.db import models
from django.core.validators import FileExtensionValidator


class HeroSlide(models.Model):
    """Слайды главной карусели на главной странице."""

    title = models.CharField(max_length=150, blank=True, verbose_name='Заголовок')
    subtitle = models.CharField(max_length=250, blank=True, verbose_name='Подзаголовок')
    image = models.ImageField(
        upload_to='hero/',
        verbose_name='Изображение',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])],
    )
    link_url = models.URLField(blank=True, verbose_name='Ссылка')
    display_order = models.PositiveIntegerField(default=0, verbose_name='Порядок показа')
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создан')

    class Meta:
        verbose_name = 'Слайд'
        verbose_name_plural = 'Слайды'
        ordering = ['display_order', '-created_at']

    def __str__(self) -> str:
        return self.title or f"Слайд #{self.pk}"


