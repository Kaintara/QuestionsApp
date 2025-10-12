from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen
from kivy.core.text import LabelBase
from kivy.metrics import sp
from kivy.animation import Animation
from game import game
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDIconButton, MDButton, MDButtonText
from kivymd.uix.textfield import MDTextField
from kivymd.uix.textfield import MDTextFieldHintText
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.fitimage import FitImage

#Screens
class SM(MDScreenManager):
    pass

class MainMenu(MDScreen):
    pass

class InGame(MDScreen):
    pass

class Rules(MDScreen):
    pass

class GamePlay(MDScreen):
    pass

class Players(MDBoxLayout):
    pass

class CircleLabel(MDCard):
    def __init__(self, text="", **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.size = (150, 150)
        self.radius = [75,]

        self.label = MDLabel(
            text=text,
            halign="center",
            valign="center",
            size_hint=(None, None),
            size=self.size,
            pos=self.pos, 
            font_style = "cataway",
        )

        self.add_widget(self.label)

class TurnBtn(MDButton):
    def __init__(self,text="", **kwargs):
        super().__init__(**kwargs)
        self.style ="tonal"
        self.size_hint = (None, None)
        self.size = (200, 50)
        #self.on_release= lambda x: self.remove()
        self.pos_hint= {"center_x":0.5,"top":0.3}
        self.elevation= 0
        self.radius= [25, 25, 25, 25]
        self.label = MDButtonText(
            text=text,
            font_style = "cataway",
            role="small",
        )
        self.add_widget(self.label)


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
        sm.add_widget(GamePlay(name="GamePlay"))
        sm.current = "Menu"
        return sm
    
    def shake_animation(self, widget):
        anim = Animation(pos_hint={"center_x": 0.48}, duration=0.05) + Animation(pos_hint={"center_x": 0.52}, duration=0.05) + Animation(pos_hint={"center_x": 0.48}, duration=0.05) + Animation(pos_hint={"center_x": 0.52}, duration=0.05)
        anim += Animation(pos_hint={"center_x": 0.5}, duration=0.05)
        anim.start(widget)

    def get_widget(self, widget, screen):
        return self.root.get_screen(screen).ids[widget]

    def hide(self,widget):
        widget.size_hint = 0,0
        widget.opacity = 0
        widget.disabled = True
    
    def show(self,widget):
        widget.opacity = 1
        widget.disabled = False

    def voting(self):
        pass

    def next_turn(self,instance):
        x = game.turn[game.current_turn]
        color = game.colours[game.current_turn]
        anss = instance.text.strip()
        game.playerAns.append({
            "name":x,
            "ans": anss,
            "colour": color
        }
        )
        self.current_turn += 1
        by = self.get_widget('bye','GamePlay')
        self.show(by)
        if self.current_turn >= len(self.turns):
            self.voting()
        else:
            self.turn_widgets()

    def pressed(self,btn):
        x = game.turn[game.current_turn]
        games = self.get_widget('GamePY','GamePlay')
        by = self.get_widget('bye','GamePlay')
        self.hide(by)
        self.hide(btn)
        nam = MDTextField(
            text = f"{game.playersQ[x]}",
            pos_hint= {"center_y":0.5,"center_x":0.5},
            mode = "filled",)
        namehint = MDTextFieldHintText(text=f"{game.playersQ[x]}")
        nam.add_widget(namehint)
        nam.bind(on_text_validate=self.next_turn())
        games.add_widget(nam)


    def turn_widgets(self):
        games = self.get_widget('GamePY','GamePlay')
        games.clear_widgets()
        x = game.turn[game.current_turn]
        i = game.current_turn
        img = FitImage(source ='S.png')
        cir = CircleLabel(text=f"{x[0]}",pos_hint={"center_x":0.5,"center_y":0.75})
        cir.theme_bg_color = "Custom"
        cir.md_bg_color = game.colours[i]
        names = MDLabel(
        text=f"{x}",
        font_style="cataway",
        halign="center",
        valign="middle",
        size_hint=(None,None),
        pos_hint={"center_x": 0.5, "center_y": 0.55})
        names.text_size = (None, None)
        names.size = (250, 50)
        btn = TurnBtn(text=f"I am {x}!")
        btn.theme_bg_color = "Custom"
        btn.md_bg_color = game.colours[i]
        btn.bind(on_release=lambda *_: self.pressed(btn))
        games.add_widget(cir)
        games.add_widget(names)
        games.add_widget(btn)

    def game_start(self):
        games = self.get_widget('GamePY','GamePlay')
        game.current_turn = 0
        game.turn = []
        game.set_up()
        game.Qsort()
        print(game.playersQ)
        self.root.current = "GamePlay"
        self.turn_widgets()

    def remove(self, widget):
        play = self.get_widget('Players','InGame')
        game.players.remove(widget.children[1].text)
        play.remove_widget(widget)
        self.player_input()

    def on_enter(self,instance):
        play = self.get_widget('Players','InGame')
        names = instance.text.strip()
        game.players.append(names)
        if not names:
            return
        print(game.players)
        entry_box = MDBoxLayout(size_hint_y=None, height="40dp")
        label = MDLabel(text=names, halign="center")
        removebtn = MDIconButton(icon="close",on_release=lambda x: self.remove(entry_box))
        entry_box.add_widget(label)
        entry_box.add_widget(removebtn)
        play.add_widget(entry_box, index=0)
        play.remove_widget(instance)

        if len(game.players) < game.num_of_players:
            self.player_input()
        else:
            self.game_start()
        

    def player_input(self):
        play = self.get_widget('Players','InGame')
        names = MDTextField(
            text = f"Player {len(game.players)+1}",
            pos_hint= {"center_y":0.5,"center_x":0.5},
            mode = "filled",)
        namehint = MDTextFieldHintText(text=f"Player {len(game.players)+1} name")
        names.add_widget(namehint)
        names.bind(on_text_validate=self.on_enter)
        play.add_widget(names, index=0)


    def start(self):
        num = self.root.get_screen('InGame').ids.Input
        err = self.get_widget('error','InGame')
        if num.text.isnumeric():
            game.num_of_players = int(num.text)
            if game.num_of_players < 3:
                num.error = True
                err.text = "Must be a number greater than 3!"
                self.shake_animation(num)
                return
            start = self.get_widget('StartBtn','InGame')
            self.hide(start)
            til = self.get_widget('GameTitle','InGame')
            til.text = "Enter each player's name!"
            num.pos_hint = {"top":0.3, "center_x":0.5}
            self.hide(num)
            play = self.get_widget('Players','InGame')
            play.clear_widgets()
            game.players = []
            self.player_input()
                

        else:
            num.error = True
            err.text = "Must be a number greater than 3!"
            self.shake_animation(num)

#Running App
if __name__ == "__main__":
    QuestionsApp().run()