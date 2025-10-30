class House:
    def __init__(self, room, color):
        self.room = room
        self.color = color
        self._window = "big window"
    #double underscore = private, single underscore = protected, when inherited protected cannot be used in child class only in main class, 
    # private class can only be acess inside of the main class and class function. public is no underscore and can be used anywhere

    def design(self):
        print("the color of the wall will be {}, and the room will be {}".format(self.color, self.room))
        print("print within a class {}".format(self._window))

class Hotel(House):
    def __init__(self, garden, floors, room, color):
        self.garden = garden
        self.floors = floors
        super().__init__(room,color)  #super function to inherit
    
    def structure(self):
        print("the most popular floor is the {}, there are {} floors in this hotel. Theres {} room available, and the color of it is {}".format(self.garden, self.floors, self.room, self.color))

obj2 = Hotel("garden", "12", "1", "red")
obj2.structure()

obj = House("office", "red")
obj.design()

obj1 = House("living room", "blue")
obj1.design()

print(obj.room)



