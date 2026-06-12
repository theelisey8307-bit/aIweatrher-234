import numpy as np

class WeatherBusinessAnalytic:
    def __init__(self):
        pass

    def calculate_apparent_temperature(self, temp: float, humidity: float) -> float:
        """
        БИЗНЕС-МЕТРИКА 1: Расчёт ощущаемой температуры (шкала Стедмана).
        Высокая влажность делает жару удушающей, а холод — более пронизывающим.
        """
        if temp > 20:
          
            e = (humidity / 100) * 6.105 * np.exp((17.27 * temp) / (237.7 + temp))
            apparent_temp = temp + 0.33 * e - 4.0
        else:
            
            apparent_temp = temp - (0.5 * (100 - humidity) / 100)
        return round(apparent_temp, 1)

    def analyze_weather_risks(self, pred_temp: float, current_humidity: float, current_pressure: int) -> dict:
        """
        БИЗНЕС-МЕТРИКА 2: Анализ коммерческих рисков и генерация директив.
        """
        apparent_temp = self.calculate_apparent_temperature(pred_temp, current_humidity)
        
       
        risk_level = "Низкий"
        business_sector = "Стандартный режим"
        demand_shift = "Стабильный спрос"
        action_plan = "Операционная деятельность в штатном режиме. Корректировки не требуются."

        
        if pred_temp < 0:
            risk_level = "Высокий (Заморозки)"
            business_sector = "ЖКХ и Логистика"
            demand_shift = "Пиковый спрос на обогреватели, незамерзающие жидкости и услуги отопления."
            action_plan = (
                "Инфраструктура: Перевести теплосети в режим повышенной нагрузки. "
                "Логистика: Ограничить движение транспорта без зимней подготовки. Риск гололедицы 85%."
            )

        # Сценарий 2: Комфортная зона для ритейла и сферы услуг
        elif 15 <= pred_temp <= 25:
            risk_level = "Минимальный"
            business_sector = "Ритейл, HoReCa, Доставка"
            demand_shift = "Рост уличного пешеходного трафика на 25-30%. Повышенный спрос на легкую одежду."
            action_plan = (
                "Маркетинг: Запустить рекламные кампании для летних террас и уличных мероприятий. "
                "Логистика: Максимально вывести курьеров на линию — ожидается рост числа заказов на ходу."
            )

        # Сценарий 3: Аномальная жара (Склады, Ритейл продуктов)
        elif pred_temp > 28:
            risk_level = "Критический (Тепловой шок)"
            business_sector = "Продуктовый ритейл, Фармацевтика, Энергетика"
            demand_shift = "Взрывной спрос на прохладительные напитки, мороженое и кондиционеры. Падение трафика ТЦ."
            action_plan = (
                "Склады: Проверить холодильное оборудование. Риск порчи скоропортящихся товаров повышен на 40%. "
                "Персонал: Сократить время нахождения сотрудников на открытом воздухе."
            )

        # Дополнительная проверка по давлению (Штормовые риски)
        # Нормальное давление ~ 1013 гПа. Если оно падает ниже 995, жди бури
        if current_pressure < 995:
            risk_level = "КРИТИЧЕСКИЙ (Штормовое предупреждение)"
            action_plan = "🚨 СРОЧНО: Закрепить конструкции на улице, приостановить авиа- и морскую логистику. Высокий риск шквального ветра."

        return {
            "predicted_temp": pred_temp,
            "apparent_temp": apparent_temp,
            "risk_level": risk_level,
            "impacted_sector": business_sector,
            "demand_forecast": demand_shift,
            "operational_action_plan": action_plan
        }
