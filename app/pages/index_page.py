import reflex as rx
from app.components.navbar import navbar
from app.components.upload_form import upload_form
from app.components.upload_history import upload_history


def index_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.el.div(upload_form(), upload_history(), class_name="max-w-4xl w-full"),
            class_name="flex flex-col items-center p-4 sm:p-8",
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )