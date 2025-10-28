import reflex as rx
from typing import TypedDict


class Upload(TypedDict):
    filename: str
    category: str
    note: str
    upload_date: str


class UploadState(rx.State):
    upload_token: str = ""
    saved_tokens: list[str] = ["tok_abc123", "tok_def456", "tok_ghi789"]
    selected_saved_token: str = ""
    categories: list[str] = ["General", "Invoices", "Reports", "Images"]
    selected_category: str = ""
    note: str = ""
    uploaded_files: list[str] = []
    upload_history: dict[str, list[Upload]] = {
        "tok_abc123": [
            {
                "filename": "image1.png",
                "category": "General",
                "note": "Initial upload",
                "upload_date": "2024-07-28",
            },
            {
                "filename": "document.pdf",
                "category": "Invoices",
                "note": "Q2 Invoice",
                "upload_date": "2024-07-29",
            },
        ]
    }

    @rx.var
    def current_uploads(self) -> list[Upload]:
        return self.upload_history.get(self.upload_token, [])

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        if not self.upload_token.strip():
            yield rx.toast.error("Upload token is required.")
            return
        if not files:
            yield rx.toast.error("No files selected.")
            return
        for file in files:
            upload_data = await file.read()
            outfile = rx.get_upload_dir() / file.name
            with outfile.open("wb") as f:
                f.write(upload_data)
            new_upload: Upload = {
                "filename": file.name,
                "category": self.selected_category or "General",
                "note": self.note,
                "upload_date": "2024-07-30",
            }
            if self.upload_token not in self.upload_history:
                self.upload_history[self.upload_token] = []
            self.upload_history[self.upload_token].append(new_upload)
        self.uploaded_files.extend([f.name for f in files])
        yield rx.toast.success(
            f"{len(files)} file(s) uploaded successfully for token {self.upload_token}"
        )
        self.note = ""
        self.selected_category = ""

    def set_upload_token_from_select(self, value: str):
        self.upload_token = value