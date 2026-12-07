#부모 클래스
class Animal:
    def _init_(self, name, sound):
        self.name=name
        self.sound=sound
        
    def make_sound(self):
        print("{0} makes a {1} sound".format(self.name, self.sound))

#자식 클래스 (Animal 클래스 상속)
class Dog(Animal):
    def _init_(self, name, breed)
        Animal._init_(self, anme, sound)
        #super()._init_(name, "bark")
        self.sound = sound
        self.breed=breed

    def info(self):
        print("0" is a {1} and it barks.".format(self.name, self.breed))

#자식 클래스 (Animal 클래스 상속)
class Cat(Animal):
    def _init_(self, anme, sound, colour):
        Animal._init_(self, name, sound)
        self.sound = sound
        self.colour = colour

    def infor(self):
        print(f"{self.name} is a {self.colour} cat and it meows")

#객체 생성
dog = Dog("Buddy", "bark", "Golden Retriever")
cat = Cat("Whiskers", "meow", "black")

#메서드 호흡
dog.make_sound() #Buddy makes a bark sound.
dog.info() #Buddy is a Golden Retriever and it barks.

cat.make_sound() #Whiskers makes a meow sound.
cat.info() #Whiskers is a black cat and it meows