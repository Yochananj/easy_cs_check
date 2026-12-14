import os

import flet as ft

class InputTextOrSelectFile(ft.Tabs):
    def __init__(self,
                 titles: list[str],
                 tab_icons: list[ft.Icons],
                 text_box_label: str,
                 allowed_file_extension: str,
                 text_box_file_path: str,
                 file_dialog_title: str,):

        super().__init__(length=2, selected_index = 0, content=[], expand=True)
        self.selected_file_path: str | None = None
        self.text_box_file_path: str = text_box_file_path
        self.allowed_file_extension: str = allowed_file_extension
        self.file_dialog_title = file_dialog_title

        # Text Page
        self.text_box = ft.TextField(
            label=text_box_label,
            value="",
            multiline=True,
            max_lines=24,
            min_lines=24,
        )


        # File Page
        self.currently_selected_file_text = ft.Text(
            value="No file selected",
            color = ft.Colors.RED
        )
        self.select_file_button = ft.TextButton(
            content="Select file",
            icon=ft.Icons.UPLOAD_FILE_ROUNDED,
        )
        self.file_selection_container = ft.Container(
            ft.Column(
                [self.currently_selected_file_text, self.select_file_button],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            alignment=ft.Alignment.CENTER,
        )

        # Tabs
        self.tab_bar = ft.TabBar(
            tabs=[
                ft.Tab(label=titles[0], icon=tab_icons[0]),
                ft.Tab(label=titles[1], icon=tab_icons[1]),
            ],

        )
        self.tab_bar_view = ft.TabBarView(
            controls=[
                ft.Container(
                    self.text_box,
                    padding=10
                ),
                ft.Container(self.file_selection_container, padding=10),
            ],
            viewport_fraction=1.0,
            height=600,
            width=400
        )
        self.content=ft.Column(
            controls=[
                self.tab_bar,
                self.tab_bar_view
            ],
        )

        # switch management
        self.select_file_button.on_click = self.select_file




    async def select_file(self):
        files = await ft.FilePicker().pick_files(
            dialog_title=self.file_dialog_title,
            allowed_extensions=[self.allowed_file_extension],
            allow_multiple=False,
            file_type=ft.FilePickerFileType.CUSTOM,
        )
        if not files:
            return
        file = files[0]
        self.selected_file_path = file.path
        self.currently_selected_file_text.value = f"Selected File: {file.name}"
        self.currently_selected_file_text.color = ft.Colors.GREEN


    def get_file_path(self):
        if self.selected_index == 0:
            os.makedirs(os.path.dirname(self.text_box_file_path), exist_ok=True)
            with open(self.text_box_file_path, "w") as file:
                file.write(self.text_box.value)
            return self.text_box_file_path
        else:
            return self.selected_file_path

