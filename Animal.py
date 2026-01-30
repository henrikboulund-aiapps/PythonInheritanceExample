import abc

class Animal(abc.ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abc.abstractmethod
    def speak(self):
        pass

