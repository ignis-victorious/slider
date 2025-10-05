#
#  Import LIBRARIES
import flet as ft


#  Import FILES
#
class ImageSlider(ft.Container):
    def __init__(self, images=list[ft.Image]) -> None:
        super().__init__()
        self.images = images
        self.width = 768
        self.border_radius = 8
        self.shadow = ft.BoxShadow(spread_radius=0, blur_radius=20, color="black")
        # self.content = images[0]

        self.buttons = self._create_buttons()
        self.switcher = ft.AnimatedSwitcher(content=images[0], duration=500, reverse_duration=500)

        self.content = ft.Stack(
            controls=[self.switcher, ft.Row(controls=self.buttons, bottom=24, alignment=ft.MainAxisAlignment.CENTER)],
            alignment=ft.Alignment.CENTER,
        )

    def did_mount(self) -> None:
        self.set_current(index=0)

    def set_current(self, index: int) -> None:
        for i, button in enumerate(iterable=self.buttons):
            button.opacity = 1 if i == index else 0.5

        # Updating controls
        self.switcher.content = self.images[index]
        self.switcher.update()

    def _create_buttons(self) -> list[ft.Container]:
        return [
            ft.Container(
                width=16,
                height=16,
                border_radius=360,
                bgcolor="white",
                opacity=0.5,
                data=index,
                on_click=self._on_button_click,
            )
            for index in range(len(self.images))
        ]

    def _on_button_click(self, e: ft.ControlEvent) -> None:
        self.set_current(index=e.control.data)  # data contains the index of image
