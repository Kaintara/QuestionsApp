from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.button import Button
from kivy.utils import get_color_from_hex
from kivy.lang.builder import Builder
from kivy.graphics import Color, RoundedRectangle

#Screens
class SM(ScreenManager):
    pass

class MainMenu(Screen):
    pass

class InGame(Screen):
    pass

class Rules(Screen):
    pass


#App Bulid
class QuestionsApp(App):
    def build(self):
        sm = SM()
        sm.add_widget(MainMenu(name="Menu"))
        sm.add_widget(InGame(name="InGame"))
        sm.add_widget(Rules(name="HowTo"))
        sm.current = "Menu"
        return sm

#Running App
if __name__ == "__main__":
    QuestionsApp().run()