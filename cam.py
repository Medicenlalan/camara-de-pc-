import cv2
from kivy.app import App
from kivy.clock import Clock
from kivy.graphics.texture import Texture
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout

class CameraWidget(Image):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.capture = cv2.VideoCapture(0)  # Usa la cámara predeterminada
        Clock.schedule_interval(self.update, 1.0 / 30)  # 30 FPS

    def update(self, dt):
        ret, frame = self.capture.read()
        if ret:
            frame = cv2.flip(frame, 0)  # Voltea verticalmente
            buf = frame.tobytes()
            texture = Texture.create(size=(frame.shape[1], frame.shape[0]), colorfmt='bgr')
            texture.blit_buffer(buf, colorfmt='bgr', bufferfmt='ubyte')
            self.texture = texture

    def on_stop(self):
        self.capture.release()

class CameraApp(App):
    def build(self):
        layout = BoxLayout()
        layout.add_widget(CameraWidget())
        return layout

    def on_stop(self):
        self.root.children[0].on_stop()

if __name__ == '__main__':
    CameraApp().run()