'''
Multiple Inheritance is a type of Inheritance where a Child class acquries the features of two or more Parent Class
'''

class Camera:
    def take_photo(self):
        print("Taking a Photo")

class MusicPalyer:
    def play_music(self):
        print("Playing Music")

class SmartPhone(Camera,MusicPalyer):
    def make_Call(self):
        print("Making a phone call")

obj=SmartPhone()
obj.take_photo()
obj.play_music()
obj.make_Call()