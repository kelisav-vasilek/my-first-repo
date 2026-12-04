from abc import ABC, abstractmethod


# ПАТТЕРН SINGLETON (Одиночка)
# Класс "Журнал учета растений" гарантирует, что у сада есть только один общий журнал
class GardenJournal:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            # Создаем журнал только при первом обращении
            cls._instance = super().__new__(cls)
            cls._instance._records = []
        return cls._instance

    def add_record(self, record: str):
        self._records.append(record)

    def show_records(self):
        print("Содержимое журнала сада:")
        for record in self._records:
            print(f" - {record}")


# ПАТТЕРН FACTORY METHOD (Фабричный метод)
# Абстрактный класс для создания растений
class Plant(ABC):
    @abstractmethod
    def grow(self):
        pass


# Конкретные растения
class Rose(Plant):
    def grow(self):
        print("Роза цветет, требуется много солнца и регулярный полив.")


class Cactus(Plant):
    def grow(self):
        print("Кактус растет, требует редкого полива и много света.")


# Абстрактная фабрика (Создатель)
class PlantFactory(ABC):
    @abstractmethod
    def create_plant(self) -> Plant:
        pass

    def plant_and_grow(self):
        # Вызов фабричного метода
        plant = self.create_plant()
        plant.grow()


# Конкретные фабрики
class RoseFactory(PlantFactory):
    def create_plant(self) -> Plant:
        return Rose()


class CactusFactory(PlantFactory):
    def create_plant(self) -> Plant:
        return Cactus()


# ПАТТЕРН ABSTRACT FACTORY (Абстрактная фабрика)
# Создает семейства взаимосвязанных объектов для разных климатических зон
# Продукт 1: Удобрение
class Fertilizer(ABC):
    @abstractmethod
    def describe(self):
        pass


class OrganicFertilizer(Fertilizer):
    def describe(self):
        print("Органическое удобрение (компост) для умеренного климата.")


class MineralFertilizer(Fertilizer):
    def describe(self):
        print("Минеральное удобрение для тропических растений.")


# Продукт 2: Система полива
class IrrigationSystem(ABC):
    @abstractmethod
    def setup(self):
        pass


class DripIrrigation(IrrigationSystem):
    def setup(self):
        print("Установлена капельная система полива (экономия воды).")


class MistIrrigation(IrrigationSystem):
    def setup(self):
        print("Установлена система туманообразования (высокая влажность).")


# Абстрактная фабрика
class GardenZoneFactory(ABC):
    @abstractmethod
    def create_fertilizer(self) -> Fertilizer:
        pass

    @abstractmethod
    def create_irrigation(self) -> IrrigationSystem:
        pass


# Конкретные фабрики для разных зон
class TemperateZoneFactory(GardenZoneFactory):
    def create_fertilizer(self) -> Fertilizer:
        return OrganicFertilizer()

    def create_irrigation(self) -> IrrigationSystem:
        return DripIrrigation()


class TropicalZoneFactory(GardenZoneFactory):
    def create_fertilizer(self) -> Fertilizer:
        return MineralFertilizer()

    def create_irrigation(self) -> IrrigationSystem:
        return MistIrrigation()


# ПАТТЕРН BUILDER (Строитель)
# Пошаговое создание сложного объекта "Цветочная клумба"
class FlowerBed:
    def __init__(self):
        self.soil = None
        self.flowers = []
        self.decor = None

    def __str__(self):
        return f"Клумба [Грунт: {self.soil}, Цветы: {', '.join(self.flowers)}, Декор: {self.decor}]"


class FlowerBedBuilder(ABC):
    @abstractmethod
    def build_soil(self): pass

    @abstractmethod
    def build_flowers(self): pass

    @abstractmethod
    def build_decor(self): pass

    @abstractmethod
    def get_result(self) -> FlowerBed: pass


# Конкретный строитель: Альпийская горка
class AlpineBedBuilder(FlowerBedBuilder):
    def __init__(self):
        self.bed = FlowerBed()

    def build_soil(self): self.bed.soil = "Каменистый грунт с песком"

    def build_flowers(self): self.bed.flowers = ["Эдельвейс", "Камнеломка"]

    def build_decor(self): self.bed.decor = "Декоративные камни"

    def get_result(self) -> FlowerBed: return self.bed


# Конкретный строитель: Розарий
class RoseGardenBuilder(FlowerBedBuilder):
    def __init__(self):
        self.bed = FlowerBed()

    def build_soil(self): self.bed.soil = "Плодородная почва с перегноем"

    def build_flowers(self): self.bed.flowers = ["Чайная роза", "Плетистая роза"]

    def build_decor(self): self.bed.decor = "Кованая арка"

    def get_result(self) -> FlowerBed: return self.bed


# Директор (управляет порядком сборки)
class GardenDirector:
    def __init__(self, builder: FlowerBedBuilder):
        self.builder = builder

    def construct_bed(self):
        self.builder.build_soil()
        self.builder.build_flowers()
        self.builder.build_decor()


# ДЕМОНСТРАЦИЯ РАБОТЫ
if __name__ == "__main__":
    print("--- 1. Проверка Singleton (Журнал сада) ---")
    journal1 = GardenJournal()
    journal1.add_record("Посажена первая роза")

    journal2 = GardenJournal()
    journal2.add_record("Кактус переставлен в тень")

    # Проверяем, что это один и тот же объект (записи добавились в общий журнал)
    print(f"journal1 и journal2 - один объект? {journal1 is journal2}")
    journal1.show_records()
    print()

    print("--- 2. Проверка Factory Method (Выращивание растений) ---")
    rose_factory = RoseFactory()
    rose_factory.plant_and_grow()

    cactus_factory = CactusFactory()
    cactus_factory.plant_and_grow()
    print()

    print("--- 3. Проверка Abstract Factory (Зоны сада) ---")


    # Клиентский код, который работает с абстрактной фабрикой
    def setup_zone(factory: GardenZoneFactory):
        fert = factory.create_fertilizer()
        irrig = factory.create_irrigation()
        fert.describe()
        irrig.setup()


    print("Настройка умеренной зоны:")
    setup_zone(TemperateZoneFactory())

    print("Настройка тропической зоны:")
    setup_zone(TropicalZoneFactory())
    print()

    print("--- 4. Проверка Builder (Создание клумбы) ---")
    # Создаем альпийскую горку
    alpine_builder = AlpineBedBuilder()
    director = GardenDirector(alpine_builder)
    director.construct_bed()
    alpine_bed = alpine_builder.get_result()
    print("Альпийская горка:", alpine_bed)

    # Создаем розарий
    rose_builder = RoseGardenBuilder()
    director = GardenDirector(rose_builder)
    director.construct_bed()
    rose_bed = rose_builder.get_result()
    print("Розарий:", rose_bed)