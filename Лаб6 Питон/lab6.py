#создаем главный класс, для всех ТС
class Car:
    def __init__(self, fuel_count, fuel_per_time, speed):
        self.fuel_count = fuel_count  # емкость бака
        self.fuel_per_time = fuel_per_time  # расход топлива
        self.speed = speed  # скорость ТС
    def calculate_max_distance(self):
        if self.fuel_per_time <= 0: #проверяем что расход топлива не равен
            return 0
        distance = (self.fuel_count / self.fuel_per_time) * 100
        return distance

#создаем подкласс для грузовика
class Truck(Car):
    def __init__(self, fuel_count, fuel_per_time, speed, cargo_weight):
        super().__init__(fuel_count, fuel_per_time, speed) #наследуем все сущ. переменные из главного класса
        self.cargo_weight = cargo_weight  #вес груза
    def cargo_fuel_compare(self):
        fuel_need = self.fuel_per_time * 2.5  #топливо на 250 км
        if fuel_need <= 0: #проверка что ненулевое значение (чтобы деление прошло нормально)
            return 0
        compare = self.cargo_weight / fuel_need
        return compare

#создаем наследник класса Car (аналогично Truck)
class Bus(Car): #прописываем от какого класса мы наследуем
    def __init__(self, fuel_count, fuel_per_time, speed, passangers_count):
        super().__init__(fuel_count, fuel_per_time, speed)
        self.passangers_count = passangers_count  #число пассажиров
    def passangers_fuel_compare(self): 
        fuel_needed = self.fuel_per_time * 2.5  #топливо на 250 км
        if fuel_needed <= 0:
            return 0
        compare = self.passangers_count / fuel_needed
        return compare #выводит отношения числа пассажиров к литру топлива
  
print('------------Автомобиль------------')
car = Car(50, 8, 90)
print(f'Максимальное расстояние Car: {car.calculate_max_distance()} км')

print('------------Грузовик------------')
truck = Truck(150, 25, 80, 5000)
print(f'Максимальное расстояние: {truck.calculate_max_distance()} км')
print(f'Соотношение груза к топливу: {truck.cargo_fuel_compare()} кг/л')

print('------------Автобус------------')
bus = Bus(120, 20, 60, 40)
print(f'Максимальное расстояние: {bus.calculate_max_distance()} км')
print(f'Соотношение пассажиров к топливу: {bus.passangers_fuel_compare()} пасс/л')
