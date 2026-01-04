# POP
class MyList:
    def __init__(self):
        self.data = []

    def pop(self, index=None):
        if len(self.data) == 0:
            print("❌ Ro‘yxat bo‘sh")
            return None

        if index is None:
            value = self.data[-1]
            self.data = self.data[:-1]
            return value

        if index < 0:
            index = len(self.data) + index

        if index < 0 or index >= len(self.data):
            print("❌ Index xato")
            return None

        value = self.data[index]
        self.data = self.data[:index] + self.data[index+1:]
        return value

    def show(self):
        print(self.data)

lst = MyList()

lst.data = [10, 20, 30, 40]

print(lst.pop())     
lst.show()          

print(lst.pop(1))    
lst.show()           

print(lst.pop(-1))   
lst.show()          

lst.pop(10)        
