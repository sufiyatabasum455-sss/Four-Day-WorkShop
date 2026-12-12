class WaterBottle:
    def __init__(self, size, color, material, dimension):
        self.size = size
        self.color = color
        self.material = material
        self.dimension = dimension 
    def drink(self):
        print(f"Drinking water from a {self.size} n1 {self.color}")
int = WaterBottle(500, "blue", "plastic", "20cm * 7cm")
print(int.size)
print(int.color)
print(int.material)
print(int.dimension)
int = WaterBottle(1000, "maroon", "steel", "40cm * 14cm")
print(int.size)
print(int.color)
print(int.material)
print(int.dimension)
int = WaterBottle(1500, "teal", "copper", "80cm * 21cm")
print(int.size)
print(int.color)
print(int.material)
print(int.dimension)