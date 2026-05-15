from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from django.urls import reverse
from .models import WeatherEntry
from .services import WeatherService
from django.db.models import Avg

class IndexView(View):
    """Главная страница с формой поиска погоды"""
    
    def get(self, request):
        context = {
            'weather_data': None,
            'search_city': request.GET.get('city', '')
        }
        
        # Если город указан в GET-параметрах
        city = request.GET.get('city')
        if city:
            weather = WeatherService.get_weather(city)
            if weather:
                context['weather_data'] = weather
            else:
                messages.error(request, f'Не удалось найти погоду для города "{city}"')
        
        return render(request, 'diary/index.html', context)
    
    def post(self, request):
        """Обработка формы поиска через POST"""
        city = request.POST.get('city')
        return redirect(f'/?city={city}')


def save_entry_view(request):
    """Сохранение записи в дневник"""
    if request.method == 'POST':
        city = request.POST.get('city')
        temperature = request.POST.get('temperature')
        condition = request.POST.get('condition')
        note = request.POST.get('note', '')
        
        if city and temperature and condition:
            entry = WeatherEntry(
                city=city,
                temperature=float(temperature),
                condition=condition,
                note=note
            )
            entry.save()
            messages.success(request, f'Запись о погоде в {city} сохранена!')
        else:
            messages.error(request, 'Ошибка при сохранении записи')
        
        return redirect('diary:index')


class HistoryView(View):
    """Страница истории записей"""
    
    def get(self, request):
        # Получение всех записей
        entries = WeatherEntry.objects.all()
        
        # Расчет средней температуры
        avg_temp = WeatherEntry.objects.aggregate(Avg('temperature'))['temperature__avg']
        
        # Статистика по городам
        cities_count = {}
        for entry in entries:
            cities_count[entry.city] = cities_count.get(entry.city, 0) + 1
        
        context = {
            'entries': entries,
            'avg_temperature': round(avg_temp, 1) if avg_temp else None,
            'total_entries': entries.count(),
            'cities_count': cities_count
        }
        
        return render(request, 'diary/history.html', context)


def delete_entry_view(request, entry_id):
    """Удаление записи из дневника"""
    entry = get_object_or_404(WeatherEntry, id=entry_id)
    entry.delete()
    messages.success(request, f'Запись о {entry.city} удалена')
    return redirect('diary:history')