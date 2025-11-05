class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __add__(self,other):#Overloading +
        return Point(self.x+other.x ,self.y+other.y)

    def __str__(self):#To print the object nicely
        return f"({self.x},{self.y})"

p1=Point(1,2)
p2=Point(3,4)
p3=Point(0,0)
p3=p1+p2
    
