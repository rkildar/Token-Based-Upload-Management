import reflex as rx
from app.states.auth_state import AuthState


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.h1(
                "Allgemeine Uploads", class_name="text-3xl font-bold text-gray-800"
            ),
            rx.el.a(
                rx.el.button(
                    "Admin",
                    class_name="px-4 py-2 bg-white text-gray-700 font-semibold rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors",
                ),
                href="/admin",
            ),
            class_name="flex justify-between items-center w-full max-w-6xl mx-auto",
        ),
        class_name="py-4 px-8 bg-gray-50/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-10",
    )