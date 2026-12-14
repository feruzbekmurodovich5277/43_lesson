class Car:
    def init(self, brand):
        self.__brand = brand 
        self.__speed = 0
    def get_brand(self):
        return self.__brand
    def get_speed(self):
        return self.__speed
    def accelerate(self,amount):
        if 0 < self.__speed < 300:
            print("Xatolik! 300 dan oshib ketadi")
        self.__speed += amount
        return self.__speed
    def brake(self,amount):
        if amount < 0:
            print("Xatolik! Manfiy bo'lib ketadi")
        else: 
            self.__speed -= amount
            return self.__speed
car = Car("BMW")
print(car.accelerate(100))   # speed: 100
print(car.accelerate(250))   # Xatolik! 300 dan oshib ketadi
print(car.brake(50))         # speed: 50
print(car.brake(100))        # Xatolik! Manfiy bo'lib ketadi