import os
from django.core.exceptions import ValidationError
from django.conf import settings


def validate_file_size(file, max_size_mb=10):
    """Валидация размера файла"""
    max_size = max_size_mb * 1024 * 1024
    if file.size > max_size:
        raise ValidationError(f'Размер файла не должен превышать {max_size_mb}MB')


def validate_image_file(file):
    """Валидация изображения"""
    ext = os.path.splitext(file.name)[1].lower()
    if ext not in settings.ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError(f'Недопустимый формат изображения. Разрешены: {", ".join(settings.ALLOWED_IMAGE_EXTENSIONS)}')
    
    validate_file_size(file, max_size_mb=5)


def validate_video_file(file):
    """Валидация видео"""
    ext = os.path.splitext(file.name)[1].lower()
    if ext not in settings.ALLOWED_VIDEO_EXTENSIONS:
        raise ValidationError(f'Недопустимый формат видео. Разрешены: {", ".join(settings.ALLOWED_VIDEO_EXTENSIONS)}')
    
    validate_file_size(file, max_size_mb=50)


def get_file_extension(file):
    """Получить расширение файла"""
    return os.path.splitext(file.name)[1].lower()


def is_image_file(file):
    """Проверить, является ли файл изображением"""
    return get_file_extension(file) in settings.ALLOWED_IMAGE_EXTENSIONS


def is_video_file(file):
    """Проверить, является ли файл видео"""
    return get_file_extension(file) in settings.ALLOWED_VIDEO_EXTENSIONS