import requests
from django.conf import settings

class WeatherService:
    """Сервис для работы с API Яндекс.Погоды"""
    
    BASE_URL = 'https://api.weather.yandex.ru/v2/informer'
    
    # Словарь для преобразования кодов погоды в читаемый текст
    CONDITION_MAP = {
        'clear': 'Ясно',
        'partly-cloudy': 'Малооблачно',
        'cloudy': 'Облачно',
        'overcast': 'Пасмурно',
        'drizzle': 'Морось',
        'light-rain': 'Небольшой дождь',
        'rain': 'Дождь',
        'heavy-rain': 'Сильный дождь',
        'showers': 'Ливень',
        'wet-snow': 'Дождь со снегом',
        'light-snow': 'Небольшой снег',
        'snow': 'Снег',
        'heavy-snow': 'Сильный снег',
        'thunderstorm': 'Гроза',
        'thunderstorm-with-rain': 'Гроза с дождем',
        'thunderstorm-with-hail': 'Гроза с градом'
    }
    
    @classmethod
    def get_weather(cls, city_name):
        """
        Получение погоды для указанного города
        
        Args:
            city_name (str): Название города на русском
            
        Returns:
            dict: Словарь с данными о погоде или None при ошибке
        """
        # Здесь нужен геокодер для преобразования названия города в координаты
        # Для упрощения используем фиксированные координаты (Москва)
        # В реальном проекте нужно использовать Яндекс.Геокодер или другой сервис
        
        coords = cls._get_city_coords(city_name)
        if not coords:
            return None
        
        headers = {
            'X-Yandex-API-Key': settings.YANDEX_WEATHER_API_KEY
        }
        
        params = {
            'lat': coords['lat'],
            'lon': coords['lon'],
            'lang': 'ru_RU'
        }
        
        try:
            response = requests.get(cls.BASE_URL, headers=headers, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Извлечение нужных данных
            fact = data.get('fact', {})
            condition_code = fact.get('condition', 'unknown')
            
            return {
                'city': city_name,
                'temp': fact.get('temp'),
                'condition': cls.CONDITION_MAP.get(condition_code, condition_code),
                'wind_speed': fact.get('wind_speed'),
                'pressure': fact.get('pressure_mm'),
                'humidity': fact.get('humidity')
            }
        except requests.RequestException as e:
            print(f"Ошибка при запросе к API: {e}")
            return None
    
    @classmethod
    def _get_city_coords(cls, city_name):
        """
        Получение координат города (упрощенная версия)
        В реальном проекте используйте геокодер
        """
        # Упрощенная база координат для тестирования
        coords_db = {
            'Москва': {'lat': 55.7558, 'lon': 37.6176},
            'Санкт-Петербург': {'lat': 59.9343, 'lon': 30.3351},
            'Новосибирск': {'lat': 55.0084, 'lon': 82.9357},
            'Екатеринбург': {'lat': 56.8389, 'lon': 60.6057},
            'Казань': {'lat': 55.7887, 'lon': 49.1221}
        }
        
        return coords_db.get(city_name)