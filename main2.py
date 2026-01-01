#Spiral pattern

import turtle    

myWn = turtle.Screen()
myWn.bgcolor("light blue") 
myWn.title("Turtle")
myPen = turtle.Turtle()
size = 0
while True:
  for i in range(4): 
    myPen.fd(size + 1)
    myPen.left(90)
    size = size - 5
  size = size + 1

 