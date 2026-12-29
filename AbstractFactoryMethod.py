# See FactoryDP.py
# till now each factory was reponsible for making only one thing that is burger, but if each factory each responsible for making more than one product then it is called abstract factory method

# now we have

# burger
# |
# |
# Basic Burger       Premium Burger

# Garlic Bread
# |
# |
# Basic Garlic Bread       Premium Garlic Bread

# Factory class
# |
# |
# Singh     King

# it provides interface for creating families of related objects without specifying their concrete objects

# eg of abstract factory method is notification system in which we can send mail notification/alert/push notification etc

from abc import abstractmethod
class Burger:
    @abstractmethod
    def makeBurger():
        pass

class BasicBurger(Burger):
    def makeBurger(self):
        print("Making Basic Burger")
class PremiumBurger(Burger):
    def makeBurger(self):
        print("Making Premium Burger")

class BasicWheatBurger(Burger):
    def makeBurger(self):
        print("Making Basic Wheat Burger")
class PremiumWheatBurger(Burger):
    def makeBurger(self):
        print("Making Premium Wheat Burger")


class GarlicBread:
    @abstractmethod
    def makeGarlicBread():
        pass

class BasicGarlicBread(GarlicBread):
    def makeGarlicBread(self):
        print("Making Basic Garlic Bread")
class PremiumGarlicBread(GarlicBread):
    def makeGarlicBread(self):
        print("Making Premium Garlic Bread")

class BasicWheatGarlicBread(GarlicBread):
    def makeGarlicBread(self):
        print("Making Basic Wheat Garlic Bread")
class PremiumWheatGarlicBread(GarlicBread):
    def makeGarlicBread(self):
        print("Making Premium Wheat Garlic Bread")


class MealFactory:
    @abstractmethod
    def createBurgerObject(self):
        pass
    @abstractmethod
    def createGarlicBreadObject(self):
        pass

class SinghBurgerFactory(MealFactory):
    def __init__(self):
        pass
    def createBurgerObject(self,type):
        if type=='basic':
            return BasicBurger()
        elif type=='premium':
            return PremiumBurger()
    def createGarlicBreadObject(self,type):
        if type=='basic':
            return BasicGarlicBread()
        elif type=='premium':
            return PremiumGarlicBread()
class KingBurgerFactory(MealFactory):
    def __init__(self):
        pass
    def createBurgerObject(self,type):
        if type=='basic':
            return BasicWheatBurger()
        elif type=='premium':
            return PremiumWheatBurger()
    def createGarlicBreadObject(self,type):
        if type=='basic':
            return BasicWheatGarlicBread()
        elif type=='premium':
            return PremiumWheatGarlicBread()


    
    
    


if __name__ == '__main__':
    singhFactoryObj=SinghBurgerFactory()
    kingFactoryObj=KingBurgerFactory()
    # singhfactburgobj=singhFactoryObj.createBurgerObject('basic')
    # singhfactburgobj.makeBurger()
    kingFactoryBurgBasicObj=kingFactoryObj.createBurgerObject('basic')
    kingFactoryBurgPremiumObj=kingFactoryObj.createBurgerObject('premium')
    kingFactoryGarlicBreadBasicObj=kingFactoryObj.createGarlicBreadObject('basic')
    kingFactoryGarlicBreadPremiumObj=kingFactoryObj.createGarlicBreadObject('premium')

    kingFactoryBurgBasicObj.makeBurger()
    kingFactoryBurgPremiumObj.makeBurger()
    kingFactoryGarlicBreadBasicObj.makeGarlicBread()
    kingFactoryGarlicBreadPremiumObj.makeGarlicBread()








