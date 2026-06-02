class Human:
    def __init__(self,name,age,gender):
        self.age = age
        self.gender = gender
        self.name = name
      
    def info(self):
        print(f'name : {self.name} , age : {self.age} , gender : {self.gender}')  
        
Vishal = Human('Vishal',24,'Male')

Vishal.info()
