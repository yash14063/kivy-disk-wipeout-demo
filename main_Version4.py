from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.datatables import MDDataTable
from kivy.metrics import dp
from kivymd.uix.snackbar import Snackbar
from kivy.clock import Clock
from kivy.core.window import Window

Window.size = (1200, 700)  # Set window size for demo

KV = '''
MDScreen:
    md_bg_color: app.theme_cls.bg_normal

    MDBoxLayout:
        orientation: "vertical"
        padding: "24dp"
        spacing: "16dp"

        MDBoxLayout:
            size_hint_y: None
            height: "90dp"
            spacing: "16dp"
            MDIcon:
                icon: "harddisk"
                size_hint_x: None
                width: "90dp"
                font_size: "90sp"
                theme_text_color: "Custom"
                text_color: app.theme_cls.primary_color
            MDBoxLayout:
                orientation: "vertical"
                MDLabel:
                    text: "Disk Wipeout"
                    font_style: "H3"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                MDLabel:
                    text: "Secure Data Erasure Tool - Cross-Platform"
                    font_style: "Subtitle1"
                    theme_text_color: "Hint"

        MDBoxLayout:
            spacing: "24dp"
            size_hint_y: None
            height: self.minimum_height

            MDCard:
                orientation: "vertical"
                size_hint_x: .6
                elevation: 8
                radius: [16]
                padding: "16dp"
                spacing: "8dp"
                MDLabel:
                    text: "Available Disks"
                    font_style: "H6"
                    theme_text_color: "Secondary"
                    bold: True
                MDDataTable:
                    id: disk_table
                    size_hint_y: None
                    height: dp(220)
                    use_pagination: False
                    column_data: [
                        ("Device Path", dp(48)),
                        ("Size", dp(32)),
                        ("Type", dp(32)),
                        ("Model", dp(60)),
                        ("Status", dp(48))
                    ]
                    row_data: app.disk_rows
                    on_row_press: app.on_disk_select(*args)
                MDRectangleFlatButton:
                    text: "Refresh"
                    icon: "refresh"
                    md_bg_color: app.theme_cls.primary_light
                    on_release: app.refresh_disks()

            MDCard:
                orientation: "vertical"
                size_hint_x: .4
                elevation: 8
                radius: [16]
                padding: "16dp"
                spacing: "8dp"
                MDLabel:
                    text: "Wipe Configuration"
                    font_style: "H6"
                    theme_text_color: "Secondary"
                    bold: True

                MDBoxLayout:
                    spacing: "8dp"
                    MDLabel:
                        text: "Wipe Method:"
                        font_style: "Body1"
                    MDRaisedButton:
                        text: "dd"
                        md_bg_color: app.theme_cls.primary_color

                    MDLabel:
                        text: "Number of Passes:"
                        font_style: "Body1"
                    MDTextField:
                        id: passes
                        hint_text: "3"
                        size_hint_x: None
                        width: dp(60)
                        input_filter: "int"
                        text: "3"

                MDBoxLayout:
                    orientation: "vertical"
                    spacing: "8dp"
                    MDLabel:
                        text: "Security Options:"
                        font_style: "Body2"
                    MDCheckbox:
                        id: verify_chk
                        active: True
                    MDLabel:
                        text: "Verify wipe after completion"
                        theme_text_color: "Custom"
                        text_color: app.theme_cls.primary_color
                    MDCheckbox:
                        id: force_chk
                        active: False
                    MDLabel:
                        text: "[color=#ff4444]Force wipe (skip confirmations)[/color]"
                        markup: True

                MDSeparator:
                MDLabel:
                    text: "Action Controls"
                    font_style: "Subtitle1"
                    theme_text_color: "Secondary"
                    bold: True

                MDBoxLayout:
                    spacing: "8dp"
                    MDRectangleFlatButton:
                        text: "Start Wipe"
                        md_bg_color: app.theme_cls.primary_color
                        on_release: app.start_wipe()
                    MDRectangleFlatButton:
                        text: "Stop"
                        md_bg_color: app.theme_cls.error_color
                        on_release: app.stop_wipe()

                MDLabel:
                    text: "Progress"
                    font_style: "Subtitle1"
                    theme_text_color: "Secondary"
                    bold: True

                MDProgressBar:
                    id: progress
                    value: 0

                MDLabel:
                    id: progress_label
                    text: "[color=#2196F3]Ready - Select a disk to begin[/color]"
                    markup: True

        MDBoxLayout:
            spacing: "16dp"
            size_hint_y: None
            height: self.minimum_height

            MDCard:
                orientation: "vertical"
                elevation: 8
                radius: [16]
                padding: "16dp"
                MDLabel:
                    text: "Disk Information"
                    font_style: "H6"
                    theme_text_color: "Secondary"
                    bold: True
                MDTextField:
                    id: disk_info
                    hint_text: "Disk details will appear here."
                    multiline: True
                    readonly: True

        MDCard:
            orientation: "vertical"
            elevation: 8
            radius: [16]
            padding: "16dp"
            MDLabel:
                text: "Operation Log"
                font_style: "H6"
                theme_text_color: "Secondary"
                bold: True

            MDTextField:
                id: log
                text: ""
                multiline: True
                readonly: True
                size_hint_y: None
                height: dp(110)
                font_size: "14sp"
                background_color: app.theme_cls.bg_dark

            MDRectangleFlatButton:
                text: "Clear Log"
                on_release: app.clear_log()

        MDLabel:
            text: "Platform: Linux | Python: 3.13.5"
            font_style: "Caption"
            halign: "right"
            theme_text_color: "Hint"
'''

class DiskBackend:
    """Simulated backend for disk operations."""
    def __init__(self):
        self.disks = [
            {'path': '/dev/nvme0n1', 'size': '931GB', 'type': 'NVME', 'model': 'CT1000P3SSD8', 'status': 'PROTECTED'},
            {'path': '/dev/sda', 'size': '931GB', 'type': 'HDD', 'model': 'TOSHIBA MQ04ABF1', 'status': 'PROTECTED'},
            {'path': '/dev/nvme0n2', 'size': '512GB', 'type': 'NVME', 'model': 'CT500P2SSD8', 'status': 'UNPROTECTED'},
        ]

    def list_disks(self):
        return self.disks

    def get_disk_info(self, path):
        for d in self.disks:
            if d['path'] == path:
                return d
        return None

    def wipe_disk(self, path, passes, verify, force):
        return f"Wiping {path} with {passes} passes. Verify: {verify}, Force: {force}"

class DiskWipeoutApp(MDApp):
    disk_rows = []

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.backend = DiskBackend()
        self.selected_disk = None
        self.wiping = False

    def build(self):
        self.theme_cls.primary_palette = "BlueGray"
        self.theme_cls.theme_style = "Dark"
        self.refresh_disks()
        return Builder.load_string(KV)

    def refresh_disks(self):
        self.disk_rows = []
        for d in self.backend.list_disks():
            self.disk_rows.append((d['path'], d['size'], d['type'], d['model'], d['status']))
        if self.root:
            self.root.ids.disk_table.row_data = self.disk_rows
        self.log("[INFO] Disk list refreshed.")

    def on_disk_select(self, instance_table, row):
        path = row[0]
        self.selected_disk = path
        info = self.backend.get_disk_info(path)
        self.root.ids.disk_info.text = (
            f"Path: {info['path']}\n"
            f"Size: {info['size']}\n"
            f"Type: {info['type']}\n"
            f"Model: {info['model']}\n"
            f"Status: {info['status']}"
        )
        self.root.ids.progress_label.text = f"[color=#2196F3]{path} selected.[/color]"

    def start_wipe(self):
        if not self.selected_disk:
            Snackbar(text="Select a disk to wipe!").open()
            return
        passes = int(self.root.ids.passes.text or "1")
        verify = self.root.ids.verify_chk.active
        force = self.root.ids.force_chk.active
        self.log(f"[ACTION] Starting wipe for {self.selected_disk}...")
        self.root.ids.progress.value = 0
        self.root.ids.progress_label.text = "[color=#FFA000]Wiping in progress...[/color]"
        self.wiping = True
        Clock.schedule_interval(lambda dt: self.simulate_progress(passes, verify, force), 0.5)

    def simulate_progress(self, passes, verify, force):
        pb = self.root.ids.progress
        pb.value += 100 / (passes * 4)
        if pb.value >= 100:
            pb.value = 100
            self.wiping = False
            self.root.ids.progress_label.text = "[color=#43A047]Wipe Complete![/color]"
            self.log(f"[SUCCESS] {self.selected_disk} wiped with {passes} passes.")
            return False
        return True

    def stop_wipe(self):
        if self.wiping:
            self.root.ids.progress.value = 0
            self.root.ids.progress_label.text = "[color=#F44336]Wipe stopped.[/color]"
            self.log(f"[STOPPED] Wipe stopped for {self.selected_disk}.")
            self.wiping = False

    def log(self, msg):
        self.root.ids.log.text += msg + "\n"

    def clear_log(self):
        self.root.ids.log.text = ""

if __name__ == "__main__":
    DiskWipeoutApp().run()