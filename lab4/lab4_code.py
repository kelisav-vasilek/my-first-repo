from abc import ABC, abstractmethod


# ПАТТЕРН STRATEGY
# Интерфейс стратегии. Любой способ передвижения обязан иметь метод move
class TransportStrategy(ABC):
    @abstractmethod
    def move(self, city: str) -> None:
        pass


# Конкретная стратегия: поездка на гастрольном автобусе
class BusTransport(TransportStrategy):
    def move(self, city: str) -> None:
        print(f"Группа едет в город {city} на гастрольном автобусе.")


# Конкретная стратегия: перелёт на самолёте
class PlaneTransport(TransportStrategy):
    def move(self, city: str) -> None:
        print(f"Группа летит в город {city} на самолёте.")


# Контекст использует стратегию, не зная её конкретной реализации
class TourManager:
    def __init__(self, strategy: TransportStrategy):
        self._strategy = strategy  # Переменная хранит ссылку на текущий выбранный транспорт

    # Метод для смены способа передвижения
    def set_strategy(self, strategy: TransportStrategy) -> None:
        self._strategy = strategy

    # Выполняем переезд, используя сохранённый способ
    def travel_to(self, city: str) -> None:
        self._strategy.move(city)


# ПАТТЕРН CHAIN OF RESPONSIBILITY
# Класс запроса. Хранит в себе тип требования из райдера
class RiderRequest:
    def __init__(self, req_type: str):
        self.req_type = req_type  # "sound" (звук), "light" (свет), "security" (охрана)


# Базовый шаблон-обработчик
class RiderHandler(ABC):
    def __init__(self):
        # Ссылка на следующего специалиста в цепочке
        self._next_handler: RiderHandler | None = None

    # Метод передачи задачи следующему обработчику
    def set_next(self, handler: "RiderHandler") -> "RiderHandler":
        self._next_handler = handler
        return handler

    # Общий порядок обработки: проверяем текущий обработчик или передаём запрос дальше
    def handle(self, request: RiderRequest) -> None:
        if self._can_handle(request):
            self._process(request)
        elif self._next_handler is not None:
            self._next_handler.handle(request)
        else:
            print(f"Требование '{request.req_type}' никому не назначено.")

    @abstractmethod
    def _can_handle(self, request: RiderRequest) -> bool:
        pass

    @abstractmethod
    def _process(self, request: RiderRequest) -> None:
        pass


# Конкретный обработчик 1: звукорежиссёр для настройки звука
class SoundEngineerHandler(RiderHandler):
    def _can_handle(self, request: RiderRequest) -> bool:
        return request.req_type == "sound"

    def _process(self, request: RiderRequest) -> None:
        print("Звукорежиссёр: проверил аппаратуру и настроил звук.")


# Конкретный обработчик 2: светооператор для настройки света
class LightOperatorHandler(RiderHandler):
    def _can_handle(self, request: RiderRequest) -> bool:
        return request.req_type == "light"

    def _process(self, request: RiderRequest) -> None:
        print("Светооператор: настроил световое шоу.")


# Конкретный обработчик 3: начальник охраны для обеспечения безопасности
class SecurityHandler(RiderHandler):
    def _can_handle(self, request: RiderRequest) -> bool:
        return request.req_type == "security"

    def _process(self, request: RiderRequest) -> None:
        print("Начальник охраны: организовал безопасность на площадке.")


# ПАТТЕРН ITERATOR
# Итератор для перебора списка песен
class SetlistIterator:
    def __init__(self, songs: list[str]):
        self._songs = tuple(songs)
        self._position = 0  # Курсор, который хранит номер текущей песни

    # Возвращает сам объект итератора
    def __iter__(self) -> "SetlistIterator":
        return self

    # Возвращает текущую песню и переключает курсор на следующую
    def __next__(self) -> str:
        # Проверяем, остались ли неперебранные песни
        if self._position >= len(self._songs):
            raise StopIteration  # Если песни закончились — завершаем обход
        song = self._songs[self._position]
        self._position += 1
        return song


# Коллекция: сет-лист концерта
class ConcertSetlist:
    def __init__(self, songs: list[str] | None = None):
        self._songs = list(songs) if songs is not None else [
            "Intro",
            "Highway to Hell",
            "Thunderstruck",
            "Back in Black",
            "Encore",
        ]

    # Создаёт и возвращает итератор, через который клиент будет перебирать песни
    def __iter__(self) -> SetlistIterator:
        return SetlistIterator(self._songs)


# ТОЧКА ВХОДА
if __name__ == "__main__":
    print("1. Паттерн Strategy")
    # Создаём контекст (менеджера тура)
    manager = TourManager(BusTransport())
    # Группа едет на автобусе
    manager.travel_to("Москва")
    # Меняем стратегию на перелёт
    manager.set_strategy(PlaneTransport())
    manager.travel_to("Санкт-Петербург")

    print("\n2. Паттерн Chain of Responsibility")
    # Собираем цепочку: Звукорежиссёр -> Светооператор -> Охрана
    sound = SoundEngineerHandler()
    light = LightOperatorHandler()
    security = SecurityHandler()
    sound.set_next(light).set_next(security)

    # Проверяем запросы для каждого специалиста и неизвестное требование
    for req in ["sound", "light", "security", "catering"]:
        print(f"\nЗапрос из райдера: {req}")
        sound.handle(RiderRequest(req))

    print("\n3. Паттерн Iterator")
    # Создаём сет-лист
    setlist = ConcertSetlist()
    # Проходимся по коллекции через итератор
    print("Сет-лист группы на сегодня:")
    for song in setlist:
        print(f" - {song}")