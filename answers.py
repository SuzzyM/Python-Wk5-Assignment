class Car:
    def __init__(self, color, model, drive, engine):
        self.color = color
        self.model = model
        self.drive = drive
        self.engine = engine

        my_car = Car()

        my_car1 = Car("red", "Mazda Cx-5", "automatic", "turbocharged")

        my_car2 = Car("blue", "Jeep Wrangler", "manual", "turbocharged")

        print(my_car1.model)
        print(my_car2.color)

        class Bike:
             def move(self):
                return "ride"
            

        class Aeroplane:
                 def move(self):
                    return "fly"
                
        for vehicles in [Bike(), Aeroplane()]:
                    print(vehicles.move())