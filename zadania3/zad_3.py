class Property:
    def __init__ (self, area, rooms: int, price, address):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address

class House(Property):
    def __init__ (self, area, rooms: int, price, address, plot: int):
        super().__init__(area, rooms, price, address)
        self.plot = plot
    def __str__ (self):
        return (f'House: area={self.area}, rooms={self.rooms}, price={self.price} PLN,'
                f' address={self.address}, plot={self.plot} m2')

class Flat(Property):
    def __init__ (self, area, rooms: int, price, address, floor):
        super().__init__(area, rooms, price, address)
        self.floor = floor
    def __str__ (self):
        return (f'Flat: area={self.area}, rooms={self.rooms}, price={self.price} PLN,'
                f' address={self.address}, floor={self.floor}')

house1 = House(120, 5, 850000, "Katowice, ul. Mickiewicza 12", plot=300)
flat1 = Flat(55, 2, 420000, "Catania, Via Etnea 5", floor=3)

print(f'{house1},\n{flat1}')
