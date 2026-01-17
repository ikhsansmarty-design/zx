class Human:
    def __init__(self, name):
        self.name = name
        self.specties = 'человек'
    def move_forward(self):
        return f'{self.name} идёт вперёд на двух ногах'
    def talk(self):
        return f'{self.name} говорит: Я человек!'
    
    
pete = Human('Петя')

print(pete.move_forward())
print(pete.talk())