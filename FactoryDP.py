# https://youtu.be/dMK4TbG29fk?si=LOAmKEDpH9JZrGAk


# from abc import abstractmethod
# class Burger:
#     @abstractmethod
#     def makeBurger():
#         pass

# class BasicBurger(Burger):
#     def makeBurger(self):
#         print("Making Basic Burger")
# class PremiumBurger(Burger):
#     def makeBurger(self):
#         print("Making Premium Burger")

# class SinghBurgerFactory:
#     def __init__(self):
#         pass
#     def createBurgerObject(self,type):
#         if type=='basic':
#             return BasicBurger()
#         elif type=='premium':
#             return PremiumBurger()

# if __name__ == '__main__':
#     factory=SinghBurgerFactory()
#     basicburgerobj=factory.createBurgerObject('basic')
#     premiumburgobj=factory.createBurgerObject('premium')
#     basicburgerobj.makeBurger()
#     premiumburgobj.makeBurger()




# Now if we there is another provider of burger such as KingBurger which provides wheat burger then we can create factory of that provider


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

class SinghBurgerFactory:
    def __init__(self):
        pass
    def createBurgerObject(self,type):
        if type=='basic':
            return BasicBurger()
        elif type=='premium':
            return PremiumBurger()
class KingBurgerFactory:
    def __init__(self):
        pass
    def createBurgerObject(self,type):
        if type=='basic':
            return BasicWheatBurger()
        elif type=='premium':
            return PremiumWheatBurger()


if __name__ == '__main__':
    singhburgfactory=SinghBurgerFactory()
    kingburgfactory=KingBurgerFactory()
    basicburgerobj=singhburgfactory.createBurgerObject('basic')
    premiumburgobj=singhburgfactory.createBurgerObject('premium')
    basicburgerobj.makeBurger()
    premiumburgobj.makeBurger()

    basickingburgerobj=kingburgfactory.createBurgerObject('basic')
    premiumkingburgobj=kingburgfactory.createBurgerObject('premium')
    basickingburgerobj.makeBurger()
    premiumkingburgobj.makeBurger()



