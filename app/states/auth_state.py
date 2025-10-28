import reflex as rx


class AuthState(rx.State):
    users: dict[str, str] = {"admin": "admin"}
    in_session: bool = False

    @rx.event
    def sign_in(self, form_data: dict):
        email = form_data.get("email", "")
        password = form_data.get("password", "")
        if self.users.get(email) == password:
            self.in_session = True
            return rx.redirect("/admin")
        yield rx.toast.error("Invalid email or password")

    @rx.event
    def sign_out(self):
        self.in_session = False
        return rx.redirect("/")

    def check_session(self):
        if not self.in_session:
            return rx.redirect("/login")