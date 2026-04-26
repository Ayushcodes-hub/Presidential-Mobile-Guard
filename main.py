from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.utils import platform

class PresidentialMobileGuard(App):
    def build(self):
        # 1. Dashboard Layout
        self.root = BoxLayout(orientation='vertical')
        self.status = Label(text="[SHIELD] 24/7 PROTECTION ACTIVE", color=(0, 1, 0, 1))
        self.root.add_widget(self.status)

        # 2. Start the Background Sentry (Android Only)
        if platform == 'android':
            self.start_service()
        
        return self.root

    def start_service(self):
        from android import python_act
        # This starts 'service.py' as a foreground process that never sleeps
        service = python_act.get_service('PresidentialGuard')
        service.start('Service Argument')

if __name__ == "__main__":
    PresidentialMobileGuard().run()