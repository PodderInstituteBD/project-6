class security:
    __password="309"
    def _init_(self,name,id):
        self.name=name
        self.id=id
    def developer(self):
        print("acess password is ",security.__password)
poo=security()
poo.developer()
