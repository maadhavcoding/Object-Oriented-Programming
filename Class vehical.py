class Car:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

modelX = Car(678, 77)
print("Model Max Speed:",modelX.max_speed)
print("Model Mileage:",modelX.mileage)