import reflex as rx
from app.pages.index_page import index_page
from app.pages.login_page import login_page
from app.pages.admin_page import admin_page
from app.states.auth_state import AuthState


def index() -> rx.Component:
    return index_page()


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", crossorigin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
app.add_page(login_page, route="/login")
app.add_page(admin_page, route="/admin", on_load=AuthState.check_session)