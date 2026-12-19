class family_member:
    def __init__(self,eye_colour,height):
        self.eye_colour=eye_colour
        self.height=height

    def ShowTraits(self):
      print("eye colour: ", self.eye_colour,"height: ",self.height)


class Kid(family_member):
    def __init__(self,weight,jump,eye_colour,height):
      self.weight=weight
      self.jump=jump
      super().__init__(eye_colour,height)

    def ShowTraits(self):
       print("weight: ",self.weight,"jump: ",self.jump)
       super().ShowTraits()

    def kid_traits(self,hobby):
       print(f" favourite hobby is {hobby} ")
ob1=Kid(40,10,"blue",150)
ob1.ShowTraits()
ob1.kid_traits("football")


print("is Kid a subclass of family_member?",issubclass(Kid,family_member))


   