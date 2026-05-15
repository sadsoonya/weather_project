from datetime import datetime

def format_temperature(temp):
    """Форматирование температуры для отображения"""
    if temp is None:
        return 'N/A'
    sign = '+' if temp > 0 else ''
    return f'{sign}{int(temp)}°C' if temp.is_integer() else f'{sign}{temp}°C'