class vector3D :
     def __init__(self ,x ,y,z):
          self.x = x
          self.y = y
          self.z = z 
     def sub(self, x1 ,x2,x3) :
          return self.x - x1 ,self.y - x2 , self.z -x3
     def add(self, x1 ,x2,x3) :
          return self.x + x1 ,self.y + x2 , self.z +x3
     def mul(self, x1 ,x2,x3) :
          return self.x * x1 ,self.y * x2 , self.z *x3
     

v= vector3D(12,32,42)
print(v.sub(34,54,67))  

v2= vector3D(12,32,42)
print(v2.add(34,54,67))


v2= vector3D(1,3,4)
print(v2.mul(3,5,7))
  
print('@' *50)

class point :
    def __init__(self , x,y):
        self.x = x
        self.y = y
    __slots__ = ('x','y')

p = point(43,45)
p.z =5 # can't add new attribute because there is __slots__ that don't allow adding and that make the class faster
 


    
         

     
          