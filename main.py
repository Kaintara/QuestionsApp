from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen
from kivy.core.text import LabelBase
from kivy.metrics import sp
from kivymd.uix.button import MDButton
from game import game

#Screens
class SM(MDScreenManager):
    pass

class MainMenu(MDScreen):
    pass

class InGame(MDScreen):
    pass

class Rules(MDScreen):
    pass

class Settings(MDScreen):
    pass


#App Bulid
class QuestionsApp(MDApp):
    def build(self):


        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Pink"
        self.theme_cls.primary_hue = "1000"

        LabelBase.register(
            name="cataway",
            fn_regular="QuestionsApp\Catways.ttf",
        )

        self.theme_cls.font_styles["cataway"] = {
            "large" : {
                "line-height": 1.64,
                "font-name": "cataway",
                "font-size": sp(50),
            },
            "medium": {
                "line-height": 1.52,
                "font-name": "cataway",
                "font-size": sp(45),
            },
            "small": {
                "line-height": 1.44,
                "font-name": "cataway",
                "font-size": sp(36),
            },
        }

        sm = SM()
        sm.add_widget(MainMenu(name="Menu"))
        sm.add_widget(InGame(name="InGame"))
        sm.add_widget(Rules(name="Rules"))
        sm.add_widget(Settings(name="Settings"))
        sm.current = "Menu"
        return sm
    
    def print1(self,text):
        print(text)

    def start(self):
        num = self.root.get_screen('InGame').ids.Input.text
        if num.isnumeric():
            game.num_of_players = int(num)
            game.set_up()

#Running App
if __name__ == "__main__":
    QuestionsApp().run()