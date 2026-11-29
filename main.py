from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.audio import SoundLoader
from kivy.utils import platform

def set_max_volume():
    if platform == 'android':
        from jnius import autoclass
        Context = autoclass('android.content.Context')
        PythonActivity = autoclass('org.kivy.android.PythonActivity')
        AudioManager = autoclass('android.media.AudioManager')
        activity = PythonActivity.mActivity
        audio_manager = activity.getSystemService(Context.AUDIO_SERVICE)
        max_vol = audio_manager.getStreamMaxVolume(AudioManager.STREAM_MUSIC)
        audio_manager.setStreamVolume(AudioManager.STREAM_MUSIC, max_vol, 0)

class SirenApp(App):
    def build(self):
        self.current_file = 'siren1.wav'
        self.sound = None

        root = BoxLayout(orientation='vertical', padding=30, spacing=20)
        root.add_widget(Label(text='СПЕЦСИГНАЛЫ', font_size='28sp', size_hint=(1, 0.15)))

        self.btn_start = Button(
            text='СТАРТ',
            font_size='36sp',
            bold=True,
            background_normal='',
            background_color=(0.9, 0.15, 0.15, 1),
            size_hint=(1, 0.5)
        )
        self.btn_start.bind(on_press=self.toggle_siren)
        root.add_widget(self.btn_start)

        modes = BoxLayout(orientation='horizontal', spacing=15, size_hint=(1, 0.2))
        self.btn_m1 = Button(text='Сирена (Wail)', font_size='18sp', background_normal='', background_color=(0.2, 0.5, 0.9, 1))
        self.btn_m2 = Button(text='Крякалка (Yelp)', font_size='18sp', background_normal='', background_color=(0.3, 0.3, 0.3, 1))
        
        self.btn_m1.bind(on_press=lambda x: self.set_mode('siren1.wav', self.btn_m1, self.btn_m2))
        self.btn_m2.bind(on_press=lambda x: self.set_mode('siren2.wav', self.btn_m2, self.btn_m1))

        modes.add_widget(self.btn_m1)
        modes.add_widget(self.btn_m2)
        root.add_widget(modes)
        return root

    def toggle_siren(self, instance):
        set_max_volume()
        if self.sound and self.sound.state == 'play':
            self.sound.stop()
            self.btn_start.text = 'СТАРТ'
            self.btn_start.background_color = (0.9, 0.15, 0.15, 1)
        else:
            self.sound = SoundLoader.load(self.current_file)
            if self.sound:
                self.sound.loop = True
                self.sound.volume = 1.0
                self.sound.play()
                self.btn_start.text = 'СТОП'
                self.btn_start.background_color = (0.15, 0.75, 0.25, 1)

    def set_mode(self, filename, active_btn, other_btn):
        self.current_file = filename
        active_btn.background_color = (0.2, 0.5, 0.9, 1)
        other_btn.background_color = (0.3, 0.3, 0.3, 1)
        if self.sound and self.sound.state == 'play':
            self.sound.stop()
            self.sound = SoundLoader.load(self.current_file)
            self.sound.loop = True
            self.sound.volume = 1.0
            self.sound.play()

if __name__ == '__main__':
    SirenApp().run()
