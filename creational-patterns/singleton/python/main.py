

class SingletonMeta(type):

    _instances = {}

    def __call__(self, *args, **kwds):
        if self not in self._instances:
            instance = super().__call__(*args, **kwds)
            self._instances[self] = instance
        return self._instances[self]

class Singelton(metaclass = SingletonMeta):
    def some_bussiness_login(self):
        return 
    
if __name__ == "__main__":
    s1 = Singelton()
    s2 = Singelton()

    if id(s1) == id(s2):
        print("if u see this singelton works")