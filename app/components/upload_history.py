import reflex as rx
from app.states.upload_state import UploadState


def upload_history() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Bisherige Uploads zum Token",
            class_name="text-2xl font-bold text-gray-800 mb-2",
        ),
        rx.cond(
            UploadState.upload_token.strip() != "",
            rx.cond(
                UploadState.current_uploads.length() > 0,
                rx.el.div(
                    rx.el.div(
                        rx.el.table(
                            rx.el.thead(
                                rx.el.tr(
                                    rx.el.th(
                                        "Dateiname",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Kategorie",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Notiz",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Datum",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                )
                            ),
                            rx.el.tbody(
                                rx.foreach(
                                    UploadState.current_uploads,
                                    lambda upload: rx.el.tr(
                                        rx.el.td(
                                            rx.el.a(
                                                upload["filename"],
                                                href=rx.get_upload_url(
                                                    upload["filename"]
                                                ),
                                                is_external=True,
                                                class_name="text-teal-600 hover:underline",
                                            ),
                                            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
                                        ),
                                        rx.el.td(
                                            rx.el.span(
                                                upload["category"],
                                                class_name="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800",
                                            ),
                                            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
                                        ),
                                        rx.el.td(
                                            upload["note"],
                                            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500 max-w-xs truncate",
                                        ),
                                        rx.el.td(
                                            upload["upload_date"],
                                            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
                                        ),
                                        class_name="hover:bg-gray-50",
                                    ),
                                ),
                                class_name="bg-white divide-y divide-gray-200",
                            ),
                            class_name="min-w-full divide-y divide-gray-200",
                        ),
                        class_name="overflow-hidden border-b border-gray-200 shadow-sm sm:rounded-lg",
                    ),
                    class_name="mt-4 align-middle inline-block min-w-full",
                ),
                rx.el.div(
                    rx.el.p(
                        "Keine Uploads für dieses Token gefunden.",
                        class_name="text-gray-500 mt-4",
                    ),
                    class_name="text-center py-8",
                ),
            ),
            rx.el.p(
                "Geben Sie ein Token ein, um den Verlauf zu sehen.",
                class_name="text-gray-500 mt-4",
            ),
        ),
        class_name="w-full mt-12",
    )