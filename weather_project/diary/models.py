from django.db import models
from django.utils import timezone

class WeatherEntry(models.Model):
    """Модель для хранения записей погодного дневника"""
    
    city = models.CharField(
        max_length=100,
        verbose_name='Город'
    )
    
    date = models.DateField(
        default=timezone.now,
        verbose_name='Дата наблюдения'
    )
    
    temperature = models.FloatField(
        verbose_name='Температура (°C)'
    )
    
    condition = models.CharField(
        max_length=50,
        verbose_name='Погодные условия'
    )
    
    note = models.TextField(
        blank=True,
        verbose_name='Заметка пользователя'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Время создания'
    )
    
    class Meta:
        verbose_name = 'Запись погоды'
        verbose_name_plural = 'Записи погоды'
        ordering = ['-date']  # Сортировка по дате (новые сверху)
    
    def __str__(self):
        return f"{self.city} - {self.date} - {self.temperature}°C"