# Fill in this file with the code from the Coding Basics - Classes exercise
class Circle:

    def __init__(self,radius, name):
        self.radius = radius
        self.name = name 

    def circunference(self):
        pi = 3.14
        circunference = 2 * pi * self.radius
        return circunference

    def getRadius(self):
        return self.radius

