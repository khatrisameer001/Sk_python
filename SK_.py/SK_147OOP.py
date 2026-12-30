c=50

class demo:
    a=10
    def test(self,a,b):
        print("-> TEST",self.a,b)
        print("TEST 2",self.c)
    c=30    

dd=demo()
print(dd.a)
dd.test(10,20)
dd.test(143,243)
print(c)
