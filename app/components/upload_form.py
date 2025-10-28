import reflex as rx
from app.states.upload_state import UploadState


def upload_form() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Neuer Allgemeiner Upload",
            class_name="text-xl font-semibold text-white p-4 rounded-t-xl",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Upload-Token",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        placeholder="z. B. tok_abc123",
                        on_change=UploadState.set_upload_token,
                        default_value=UploadState.upload_token,
                        class_name="w-full px-3 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-teal-500 focus:border-transparent",
                    ),
                    class_name="flex-1",
                ),
                rx.el.div(
                    rx.el.label(
                        "Gespeicherte Tokens",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.select(
                        rx.el.option("Auswählen...", value="", disabled=True),
                        rx.foreach(
                            UploadState.saved_tokens,
                            lambda token: rx.el.option(token, value=token),
                        ),
                        on_change=UploadState.set_upload_token_from_select,
                        value=UploadState.upload_token,
                        class_name="w-full px-3 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-teal-500 focus:border-transparent",
                    ),
                    class_name="flex-1",
                ),
                class_name="grid md:grid-cols-2 gap-6 mb-6",
            ),
            rx.upload.root(
                rx.el.div(
                    rx.el.div(
                        rx.icon("cloud_upload", class_name="w-12 h-12 text-gray-400"),
                        rx.el.p(
                            "Bilder hierher ziehen oder klicken, um auszuwählen",
                            class_name="text-gray-600 font-medium",
                        ),
                        rx.el.p(
                            "Erlaubte Formate: Bilder. Nutzen Sie die Kamerafunktion Ihres Geräts.",
                            class_name="text-xs text-gray-500",
                        ),
                        rx.el.button(
                            "Dateien auswählen",
                            type="button",
                            class_name="mt-4 px-4 py-2 bg-gray-200 text-gray-800 font-semibold rounded-lg hover:bg-gray-300 transition-colors",
                        ),
                        class_name="text-center",
                    ),
                    class_name="flex items-center justify-center w-full p-8 border-2 border-dashed border-gray-300 rounded-lg bg-gray-50 hover:bg-gray-100 transition-colors cursor-pointer",
                ),
                id="upload_area",
                multiple=True,
                accept={"image/png": [".png"], "image/jpeg": [".jpeg", ".jpg"]},
                class_name="mb-6",
            ),
            rx.el.div(
                rx.foreach(
                    rx.selected_files("upload_area"),
                    lambda file: rx.el.div(
                        rx.el.p(file, class_name="text-sm font-medium text-gray-800"),
                        class_name="bg-teal-50 border border-teal-200 rounded-md px-3 py-2",
                    ),
                ),
                class_name="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-2 mb-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Kategorie",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.select(
                        rx.el.option("Bitte auswählen...", value="", disabled=True),
                        rx.foreach(
                            UploadState.categories,
                            lambda category: rx.el.option(category, value=category),
                        ),
                        on_change=UploadState.set_selected_category,
                        value=UploadState.selected_category,
                        class_name="w-full px-3 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-teal-500 focus:border-transparent",
                    ),
                    class_name="flex-1",
                ),
                rx.el.div(
                    rx.el.label(
                        "Notiz (optional)",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.textarea(
                        placeholder="Gilt für alle neu hochgeladenen Bilder dieses Vorgangs",
                        on_change=UploadState.set_note,
                        class_name="w-full h-24 px-3 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-teal-500 focus:border-transparent",
                        default_value=UploadState.note,
                    ),
                    class_name="flex-1",
                ),
                class_name="grid md:grid-cols-2 gap-6 mb-6",
            ),
            rx.el.button(
                "Upload-Vorgang starten & Bilder hochladen",
                on_click=UploadState.handle_upload(
                    rx.upload_files(upload_id="upload_area")
                ),
                class_name="w-full py-3 px-4 bg-teal-500 text-white font-semibold rounded-lg shadow-md hover:bg-teal-600 focus:outline-none focus:ring-2 focus:ring-teal-500 focus:ring-opacity-75 transition-all",
            ),
            class_name="p-6",
        ),
        class_name="bg-white rounded-xl shadow-md border border-gray-200",
        bg="#317873",
    )