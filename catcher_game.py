import random
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.uix.widget import Widget
from kivy.uix.label import Label

Window.size = (360, 640)

class CatcherGame(Widget):
  def __init__(self, **kwargs):
    super().__init__(**kwargs)
    self.score = 0

    self.score_label = Label(
      text="Score: 0",
      font_size="24sp",
      pos=(20, Window.height -60),
      size_hint=(None, None),
    )
    self.add_widget(self.score_label)

    with self.canvas:
      Color(0.2, 0.7, 1, 1)
      self.player=Rectangle(pos=(130, 40), size=(100, 20))

      Color(1, 0.4, 0.2, 1)
      self.item = Rectangle(pos=(160, Window.height), size=(30, 30))

      Clock.schedule_interval(self.update, 1.0 / 60.0)

  def on_touch_move(self, touch):
      new_x = touch.x -(self.player.size[0] / 2)
      new_x = max(0, min(new_x, Window.width - self.player.size[0]))
      self.player.pos = (new_x, self.player.pos[1])

  def update(self, dt):
      x, y = self.item.pos
      y -= 300 * dt

      px, py = self.player.pos
      pw, ph = self.player.size
      iw, ih = self.item.size

      if px < x + iw and px + pw > x and py < y + ih and py + ph > y:
         self.score += 1
         self.score_label.text = f"Score: {self.score}"
         y = Window.height
         x = random.randint(0, int (Window.width - iw))

      elif y < 0:
         self.score = 0
         self.score_label.text = "Score: 0"
         y = Window.height
         x = random.randint(0, int(Window.width - iw))

      self.item.pos = (x, y)

class MobileGameApp(App):
  def build(self):
    return CatcherGame()


if __name__ == "__main__":
  MobileGameApp().run()                
         