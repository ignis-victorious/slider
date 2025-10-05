#
#  Import LIBRARIES
import flet as ft

#  Import FILES
from ui.components import ImageSlider

#


def main(page: ft.Page) -> None:
    page.bgcolor = "white"
    page.title = "Image Slider"
    page.padding = 0
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.add(
        # ft.Text(value="Hi this is me!", size=22, color="red"),
        ImageSlider(
            images=[
                ft.Image("image_1.jpg", aspect_ratio=16 / 9, fit=ft.BoxFit.COVER),
                ft.Image("image_2.jpg", aspect_ratio=16 / 9, fit=ft.BoxFit.COVER),
                ft.Image("image_3.jpg", aspect_ratio=16 / 9, fit=ft.BoxFit.COVER),
            ]
        ),
    )


ft.run(main=main, assets_dir="assets")


# def main(page: ft.Page) -> None:
#     counter = ft.Text(value="0", size=50, data=0)

#     def increment_click(e) -> None:
#         counter.data += 1
#         counter.value = str(counter.data)
#         counter.update()

#     page.floating_action_button = ft.FloatingActionButton(
#         icon=ft.Icons.ADD, on_click=increment_click
#     )
#     page.add(
#         ft.SafeArea(
#             expand=True,
#             content=ft.Container(
#                 content=counter,
#                 alignment=ft.Alignment.center(),
#             ),
#         )
#     )


# ft.run(main=main)
