class vehicle :
    def __init__(self,ms,ma):
        self.max_speed = ms
        self.mileage = ma
model = vehicle(260,13)
print("Model maximum speed is",model.max_speed)
print("Model mileage is",model.mileage)
model2 = vehicle(290,18)
print("Model maximum speed is",model2.max_speed)
print("Model mileage is",model2.mileage)
model3 = vehicle(300,20)
print("Model maximum speed is",model3.max_speed)
print("Model mileage is",model3.mileage)