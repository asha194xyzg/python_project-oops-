class person:
    __name="Asha Alin"
    def __Hell0(self):
        print("Hello World")
    def welcom(self):
        self.__Hell0()
p1=person()
print(p1.welcom())


class car:
    colour="Blue"
    # use decoreter
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stoped")
class toyotacar(car):
    def __init__(self,name):
        self.name=name
c1=toyotacar("Fortuner")
print(c1.start(), c1.stop(),c1.colour)
    
    
        
        
        