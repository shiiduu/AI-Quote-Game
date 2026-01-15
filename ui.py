import flet as ft
from embedding_engine import EmbeddingEngine
from game_logic import round_manager

def main(page: ft.Page):
    page.title = "QuoteGame"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 40
    page.bgcolor = ft.Colors.BLUE_GREY_50

    engine = EmbeddingEngine()
    round_data = round_manager(engine)

    quote_text = ft.Text(
        round_data["quote_text"],
        size=28,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
        selectable=True,
        color=ft.Colors.BLUE_GREY_900,
        expand=True,
    )
    source_text = ft.Text(
        f"Quelle: {round_data['source']}",
        size=16,
        italic=True,
        color=ft.Colors.BLUE_GREY_400,
        text_align=ft.TextAlign.CENTER,
        expand=True,
    )
    result_text = ft.Text("", size=20, weight=ft.FontWeight.W_600, color=ft.Colors.GREEN_700)

    def next_round(_=None):
        nonlocal round_data
        round_data = round_manager(engine)
        quote_text.value = round_data["quote_text"]
        source_text.value = f"Quelle: {round_data['source']}"
        result_text.value = ""
        for i, btn in enumerate(choice_buttons.controls):
            btn.text = round_data["choices"][i]
            btn.disabled = False
        page.update()

    def on_choice_click(e):
        selected = e.control.text
        for btn in choice_buttons.controls:
            btn.disabled = True
        if selected == round_data["correct_author"]:
            result_text.value = "Richtig!"
            result_text.color = ft.Colors.GREEN_700
        else:
            result_text.value = f"Falsch! Richtige Antwort: {round_data['correct_author']}"
            result_text.color = ft.Colors.RED_700
        page.update()

    choice_buttons = ft.Row(
        [
            ft.ElevatedButton(
                text=choice,
                expand=True,
                height=50,
                on_click=on_choice_click,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=12),
                    bgcolor=ft.Colors.BLUE_100,
                    color=ft.Colors.BLUE_GREY_900,
                ),
            )
            for choice in round_data["choices"]
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=20,
    )

    next_button = ft.ElevatedButton(
        "Nächste Runde",
        icon=ft.Icons.REFRESH,
        on_click=next_round,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
            bgcolor=ft.Colors.BLUE_200,
            color=ft.Colors.BLUE_GREY_900,
        ),
    )

    card = ft.Container(
        content=ft.Column([
            quote_text,
            source_text,
            ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
            choice_buttons,
            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
            result_text,
            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
            next_button,
        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        padding=30,
        border_radius=16,
        bgcolor=ft.Colors.WHITE,
        shadow=ft.BoxShadow(blur_radius=16, color=ft.Colors.BLUE_GREY_100, offset=ft.Offset(0, 4)),
        width=600,
        expand=True,
        alignment=ft.alignment.center,
    )

    page.add(card)

if __name__ == "__main__":
    ft.app(target=main)