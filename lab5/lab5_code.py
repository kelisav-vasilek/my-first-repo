from abc import ABC, abstractmethod

# ПАТТЕРН PROXY
# Идея: защищаем финансовые отчёты тура паролем и подгружаем их только при разрешённом доступе.
class FinanceReport(ABC):
    @abstractmethod
    def get_profit(self) -> int:
        pass


# Реальный объект: хранит финансовые данные тура
class TourFinance(FinanceReport):
    def __init__(self):
        self._profit = 1500000
        print("Загрузка финансовых данных из бухгалтерии...")

    def get_profit(self) -> int:
        return self._profit


# Заместитель: проверяет доступ и создаёт реальный объект только при необходимости
class FinanceProxy(FinanceReport):
    def __init__(self, password: str):
        self._password = password
        self._real_finance: TourFinance | None = None  # Создаётся при первом разрешённом запросе

    def get_profit(self) -> int:
        if self._password != "admin123":
            raise PermissionError("Доступ запрещён: неверный пароль.")

        if self._real_finance is None:
            self._real_finance = TourFinance()

        return self._real_finance.get_profit()


# ПАТТЕРН ADAPTER
# Идея: сайт группы отправляет заявки на билеты в виде текста, а сторонний сервис ждёт словарь.
class ExternalTicketService:
    def __init__(self):
        self.orders: list[dict] = []

    def sell_ticket(self, data: dict) -> None:
        self.orders.append(data)
        print(f"[Сторонний сервис] Билет оформлен: {data}")


# Клиентский метод сайта группы: отправляет заявку в виде простой строки
def send_website_order(sender, order_text: str) -> None:
    sender.send(order_text)


# Многоразовый адаптер: не хранит данные конкретного заказа, а преобразует каждый вызов «на лету»
class TicketAdapter:
    def __init__(self, external_service: ExternalTicketService):
        self._external = external_service

    # Ожидает строку вида "Концерт | Цена | Описание" и собирает словарь для стороннего сервиса
    def send(self, text: str) -> None:
        parts = [part.strip() for part in text.split("|")]
        concert_name = parts[0] if len(parts) > 0 and parts[0] else "Неизвестный концерт"
        price = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
        note = parts[2] if len(parts) > 2 else ""

        payload = {
            "event": concert_name,
            "cost": price,
            "note": note,
        }
        self._external.sell_ticket(payload)


# ПАТТЕРН BRIDGE
# Идея: независимо комбинируем тип выступления группы (акустика/электричество) и площадку (стадион/паб).
class Venue(ABC):
    @abstractmethod
    def setup_stage(self, mode: str) -> None:
        pass


class Stadium(Venue):
    def setup_stage(self, mode: str) -> None:
        print(f"Площадка «Стадион»: большие экраны и линейный массив под формат «{mode}».")


class Pub(Venue):
    def setup_stage(self, mode: str) -> None:
        print(f"Площадка «Паб»: компактная сцена и звук под формат «{mode}».")


# Абстракция: задаёт формат концерта и хранит ссылку на площадку
class Concert(ABC):
    def __init__(self, venue: Venue):
        self._venue = venue  # Связь с реализацией через композицию

    @abstractmethod
    def play(self) -> None:
        pass


class AcousticConcert(Concert):
    def play(self) -> None:
        print("Формат: акустический сет с акустическими гитарами.")
        self._venue.setup_stage("акустика")


class ElectricConcert(Concert):
    def play(self) -> None:
        print("Формат: электрический рок-сет со световым шоу.")
        self._venue.setup_stage("электричество")


# ТОЧКА ВХОДА
if __name__ == "__main__":
    print("1. Паттерн Proxy")
    # Запрос без прав
    manager_view = FinanceProxy("qwerty")
    try:
        print(manager_view.get_profit())
    except PermissionError as err:
        print(err)

    # Запрос с правами: реальный объект создаётся только здесь
    director_view = FinanceProxy("admin123")
    print(f"Прибыль тура: {director_view.get_profit()} руб.")
    print()

    print("2. Паттерн Adapter")
    external_api = ExternalTicketService()
    adapter = TicketAdapter(external_api)

    # Один и тот же адаптер используется для разных концертов и билетов
    send_website_order(adapter, "Рок-тур 2026 | 5000 | VIP-билет на танцпол")
    send_website_order(adapter, "Акустика в клубе | 2500 | Место за столиком")
    print()

    print("3. Паттерн Bridge")
    stadium = Stadium()
    pub = Pub()

    # Можно комбинировать любой формат концерта с любой площадкой без новых классов связок
    ElectricConcert(stadium).play()
    AcousticConcert(pub).play()