import flet as ft
import datetime

# --- CONFIGURATION & THEME ---
BG_COLOR = "#05050a"
ACCENT_RED = "#ff2a6d"
ACCENT_BLUE = "#05d9e8"
ACCENT_PURPLE = "#d100d1"
CARD_BG = "#0d1117"
FONT_FAMILY = "Courier New"

def main(page: ft.Page):
    page.title = "B for Barta"
    page.bgcolor = BG_COLOR
    page.padding = 0
    page.theme_mode = ft.ThemeMode.DARK
    page.fonts = {"Cyber": "https://github.com/google/fonts/raw/main/apache/robotomono/RobotoMono-Bold.ttf"}
    page.theme = ft.Theme(font_family="Cyber")

    # App State
    user_data = {"name": "Guest"}

    # --- UI COMPONENTS ---
    
    def sharp_border_container(content, color=ACCENT_BLUE, padding=10):
        return ft.Container(
            content=content,
            border=ft.border.all(1, color),
            padding=padding,
            border_radius=0,
        )

    # --- CHAT VIEW COMPONENTS ---
    chat_messages = ft.Column(scroll=ft.ScrollMode.ADAPTIVE, expand=True, spacing=15)
    
    def create_chat_bubble(sender, text, time, is_me):
        color = ACCENT_PURPLE if is_me else ACCENT_BLUE
        return ft.Column([
            ft.Row([
                ft.Container(
                    content=ft.Column([
                        ft.Text(f"{sender.upper()}", size=10, color=color, weight="bold"),
                        ft.Text(text, color="white", size=14),
                        ft.Text(time, size=9, color="#555555", text_align=ft.TextAlign.RIGHT),
                    ], spacing=2),
                    padding=12,
                    border=ft.border.all(1, color),
                    border_radius=0,
                    bgcolor="#0a0a15",
                    width=280,
                )
            ], alignment=ft.MainAxisAlignment.END if is_me else ft.MainAxisAlignment.START)
        ])

    def send_message(e):
        if msg_input.value:
            timestamp = datetime.datetime.now().strftime("%H:%M")
            # Broadcast to all connected users
            page.pubsub.send_all({"user": user_data["name"], "text": msg_input.value, "time": timestamp})
            msg_input.value = ""
            page.update()

    def on_broadcast(data):
        is_me = data["user"] == user_data["name"]
        chat_messages.controls.append(create_chat_bubble(data["user"], data["text"], data["time"], is_me))
        page.update()

    page.pubsub.subscribe(on_broadcast)

    msg_input = ft.TextField(
        hint_text="TYPE TRANSMISSION...",
        border_color=ACCENT_RED,
        expand=True,
        border_radius=0,
        color="white",
        on_submit=send_message
    )

    # --- MAIN CHAT INTERFACE ---
    chat_screen = ft.Row([
        # Sidebar
        ft.Container(
            width=250,
            bgcolor="#080810",
            padding=20,
            border=ft.border.only(right=ft.BorderSide(1, "#222")),
            content=ft.Column([
                ft.Text("CHANNELS", color=ACCENT_RED, weight="bold", size=18),
                ft.Divider(color="#333"),
                sharp_border_container(ft.Text("ALPHA TEAM", color=ACCENT_BLUE), ACCENT_BLUE),
                sharp_border_container(ft.Text("PROJECT PHOENIX", color="white"), "#333"),
                sharp_border_container(ft.Text("SECURE COMMS", color="white"), "#333"),
                ft.Spacer(),
                ft.Text(f"LOGGED AS: {user_data['name']}", size=10, color=ACCENT_PURPLE)
            ], spacing=15)
        ),
        # Message Area
        ft.Container(
            expand=True,
            padding=20,
            content=ft.Column([
                ft.Row([
                    ft.Text("B FOR BARTA", size=22, color=ACCENT_RED, weight="bold"),
                    ft.Row([
                        sharp_border_container(ft.Text("SETTINGS", size=10, color=ACCENT_RED), ACCENT_RED, 5),
                        sharp_border_container(ft.Text("LOGOUT", size=10, color=ACCENT_BLUE), ACCENT_BLUE, 5),
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(color=ACCENT_RED, height=1),
                chat_messages,
                ft.Row([
                    msg_input,
                    ft.Container(
                        content=ft.Text("SEND", color="black", weight="bold"),
                        bgcolor=ACCENT_BLUE,
                        padding=ft.padding.symmetric(horizontal=20, vertical=15),
                        on_click=send_message,
                        cursor=ft.MouseCursor.CLICK
                    )
                ])
            ])
        )
    ], expand=True)

    # --- LOGIN SCREEN ---
    name_input = ft.TextField(label="ENTER CODENAME", border_color=ACCENT_BLUE, border_radius=0)
    
    def enter_chat(e):
        if name_input.value:
            user_data["name"] = name_input.value
            page.clean()
            page.add(chat_screen)
            # Footer - Copyright
            page.add(ft.Container(
                content=ft.Text("© 2024 BABAI - ALL RIGHTS RESERVED", size=10, color="#444"),
                alignment=ft.alignment.center, padding=10
            ))
            page.update()

    login_screen = ft.Container(
        content=ft.Column([
            ft.Text("B FOR BARTA", size=40, color=ACCENT_RED, weight="bold"),
            ft.Text("SECURE COMMUNICATION INTERFACE", color=ACCENT_BLUE, size=12),
            ft.Container(height=20),
            name_input,
            ft.Container(
                content=ft.Text("INITIALIZE CONNECTION", color="black", weight="bold"),
                bgcolor=ACCENT_RED,
                padding=20,
                width=300,
                alignment=ft.alignment.center,
                on_click=enter_chat,
                cursor=ft.MouseCursor.CLICK
            ),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.MainAxisAlignment.CENTER),
        expand=True
    )

    page.add(login_screen)

ft.app(target=main)
