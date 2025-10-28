import reflex as rx
from app.states.auth_state import AuthState


def login_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "Admin Login",
                class_name="text-2xl font-bold text-center text-gray-800 mb-6",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label(
                        "Email", class_name="block text-sm font-medium text-gray-700"
                    ),
                    rx.el.input(
                        type="email",
                        id="email",
                        placeholder="admin",
                        class_name="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-teal-500 focus:border-teal-500",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Password", class_name="block text-sm font-medium text-gray-700"
                    ),
                    rx.el.input(
                        type="password",
                        id="password",
                        placeholder="admin",
                        class_name="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-teal-500 focus:border-teal-500",
                    ),
                    class_name="mb-6",
                ),
                rx.el.button(
                    "Sign In",
                    type="submit",
                    class_name="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-teal-600 hover:bg-teal-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-teal-500",
                ),
                on_submit=AuthState.sign_in,
                reset_on_submit=True,
            ),
            class_name="max-w-md w-full bg-white p-8 rounded-xl shadow-lg border border-gray-200",
        ),
        class_name="min-h-screen flex items-center justify-center bg-gray-50 font-['Inter']",
    )