class Engine:
    def __init__(self):
        self.speed = 0

    def increase(self):
        self.speed += 1

    def decrease(self):
        if self.speed > 0:
            self.speed -= 1

    def update_speed(self, car_speed):
        pass


class GasolineEngine(Engine):
    def update_speed(self, car_speed):
        self.speed = car_speed


class ElectronicEngine(Engine):
    def update_speed(self, car_speed):
        self.speed = car_speed


class MixedHybridEngine(Engine):
    def __init__(self):
        self.gas_engine = GasolineEngine()
        self.electric_engine = ElectronicEngine()
        self.active_engine = None

    def update_speed(self, car_speed):
        if car_speed < 50:
            self.active_engine = self.electric_engine
        else:
            self.active_engine = self.gas_engine
        self.active_engine.update_speed(car_speed)

    def increase(self):
        if self.active_engine:
            self.active_engine.increase()

    def decrease(self):
        if self.active_engine:
            self.active_engine.decrease()


class Car:
    def __init__(self, engine):
        self.engine = engine
        self.speed = 0

    def start(self):
        self.speed = 0
        self.engine.update_speed(self.speed)

    def stop(self):
        self.speed = 0
        self.engine.update_speed(self.speed)

    def accelerate(self):
        if self.speed < 200:
            self.speed += 20
            self.engine.update_speed(self.speed)

    def brake(self):
        if self.speed > 0:
            self.speed -= 20
            self.engine.update_speed(self.speed)

    def change_engine(self, new_engine):
        self.engine = new_engine
        self.engine.update_speed(self.speed)


class CarFactory:
    @staticmethod
    def create_car(engine_type):
        if engine_type == "gas":
            return Car(GasolineEngine())
        elif engine_type == "electric":
            return Car(ElectronicEngine())
        elif engine_type == "hybrid":
            return Car(MixedHybridEngine())
        else:
            raise ValueError("Unknown engine type")


if __name__ == "__main__":
    car1 = CarFactory.create_car("gas")
    car2 = CarFactory.create_car("electric")
    car3 = CarFactory.create_car("hybrid")

    car1.start()
    car1.accelerate()
    car1.accelerate()
    print("Car1 Speed:", car1.speed)

    car1.change_engine(MixedHybridEngine())
    car1.accelerate()
    print("Car1 Speed after engine change:", car1.speed)

    car3.start()
    car3.accelerate()
    car3.accelerate()
    car3.accelerate()
    print("Car3 Speed:", car3.speed)