from trigonometria.circleClass import Circle

circle1 = Circle(1, "meuCirculo")

print("O tipo da variavel circle1 e", type(circle1))

print("O Raio de circle1 e: ", circle1.getRadius())
print("A circunferencia do circulo circle1 e: ", circle1.circunference())


circle2 = Circle(10, "Circulo2")

print("O tipo da variavel circle2 e", type(circle2))

print("O Raio de circle2 e: ", circle2.getRadius())
print("A circunferencia do circulo circle2 e: ", circle2.circunference())
