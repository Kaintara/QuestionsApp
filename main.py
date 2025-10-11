from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen
from kivy.core.text import LabelBase
from kivy.metrics import sp
from kivy.animation import Animation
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
    
    def shake_animation(self, widget):
        anim = Animation(pos_hint={"center_x": 0.48}, duration=0.05) + Animation(pos_hint={"center_x": 0.52}, duration=0.05) + Animation(pos_hint={"center_x": 0.48}, duration=0.05) + Animation(pos_hint={"center_x": 0.52}, duration=0.05)
        anim += Animation(pos_hint={"center_x": 0.5}, duration=0.05)
        anim.start(widget)

    def get_widget(self, widget, screen):
        return self.root.get_screen(screen).ids[widget]

    def hide(self,widget):
        widget.size_hint = (0,0)
        widget.opacity = 0
        widget.disabled = True
    
    def show(self,widget):
        widget.opacity = 1
        widget.disabled = False
        

    def start(self):
        num = self.root.get_screen('InGame').ids.Input
        if num.text.isnumeric():
            game.num_of_players = int(num.text)
            if game.num_of_players < 3:
                num.error = True
                self.shake_animation(num)
                return
            
            game.set_up()
            start = self.get_widget('StartBtn','InGame')
            submit = self.get_widget('SubmitBtn','InGame')
            self.hide(start)
            self.show(submit)

        else:
            num.error = True
            num.hint_text = "Must be a number greater than 3!"
            self.shake_animation(num)

#Running App
if __name__ == "__main__":
    QuestionsApp().run()