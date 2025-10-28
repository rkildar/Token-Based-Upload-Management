import reflex as rx
from app.states.auth_state import AuthState
from app.states.admin_state import AdminState


def management_section(
    title: str,
    items: list[str],
    placeholder: str,
    new_item_var: rx.Var,
    on_change,
    on_add,
    on_remove,
) -> rx.Component:
    return rx.el.div(
        rx.el.h3(title, class_name="text-lg font-semibold text-gray-800 mb-4"),
        rx.el.div(
            rx.el.input(
                placeholder=placeholder,
                on_change=on_change,
                class_name="flex-grow px-3 py-2 border border-gray-300 rounded-l-md focus:outline-none focus:ring-teal-500 focus:border-teal-500",
                default_value=new_item_var,
            ),
            rx.el.button(
                "Add",
                on_click=on_add,
                class_name="px-4 py-2 bg-teal-500 text-white font-semibold rounded-r-md hover:bg-teal-600 transition-colors",
            ),
            class_name="flex mb-4",
        ),
        rx.el.ul(
            rx.foreach(
                items,
                lambda item: rx.el.li(
                    rx.el.span(item, class_name="flex-grow"),
                    rx.el.button(
                        rx.icon("trash-2", class_name="w-4 h-4"),
                        on_click=lambda: on_remove(item),
                        class_name="text-red-500 hover:text-red-700",
                    ),
                    class_name="flex items-center justify-between p-3 bg-gray-50 rounded-md mb-2 border border-gray-200",
                ),
            ),
            class_name="space-y-2",
        ),
        class_name="bg-white p-6 rounded-lg shadow-sm border",
    )


def admin_page() -> rx.Component:
    return rx.el.div(
        rx.el.header(
            rx.el.div(
                rx.el.h1(
                    "Admin Dashboard", class_name="text-3xl font-bold text-gray-800"
                ),
                rx.el.button(
                    "Sign Out",
                    on_click=AuthState.sign_out,
                    class_name="px-4 py-2 bg-red-500 text-white font-semibold rounded-lg hover:bg-red-600",
                ),
                class_name="flex justify-between items-center w-full max-w-7xl mx-auto",
            ),
            class_name="py-4 px-8 bg-gray-50/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-10",
        ),
        rx.el.main(
            rx.el.div(
                management_section(
                    "User Management",
                    AdminState.users,
                    "New user email...",
                    AdminState.new_user,
                    AdminState.set_new_user,
                    lambda: AdminState.add_item("user"),
                    lambda item: AdminState.remove_item("user", item),
                ),
                management_section(
                    "Token Management",
                    AdminState.tokens,
                    "New token...",
                    AdminState.new_token,
                    AdminState.set_new_token,
                    lambda: AdminState.add_item("token"),
                    lambda item: AdminState.remove_item("token", item),
                ),
                management_section(
                    "Department Management",
                    AdminState.departments,
                    "New department...",
                    AdminState.new_department,
                    AdminState.set_new_department,
                    lambda: AdminState.add_item("department"),
                    lambda item: AdminState.remove_item("department", item),
                ),
                management_section(
                    "Category Management",
                    AdminState.categories,
                    "New category...",
                    AdminState.new_category,
                    AdminState.set_new_category,
                    lambda: AdminState.add_item("category"),
                    lambda item: AdminState.remove_item("category", item),
                ),
                class_name="grid md:grid-cols-2 gap-8",
            ),
            class_name="max-w-7xl mx-auto p-8",
        ),
        class_name="min-h-screen bg-gray-100 font-['Inter']",
    )