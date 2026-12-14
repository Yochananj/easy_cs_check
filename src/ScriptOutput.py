import flet as ft

class OutputAndComparison(ft.Tabs):
    def __init__(self,
                 titles: list[str],
                 tab_icons: list[ft.Icons],
                 allowed_file_extension: str,
                 file_dialog_title: str):

        super().__init__(length=2, selected_index=0, content=[])
        self.selected_file_path: str | None = None
        self.allowed_file_extension: str = allowed_file_extension
        self.file_dialog_title = file_dialog_title

        # Text Page
        self.text = ft.Text(
            value="Your code output will appear here...",
            color=ft.Colors.GREEN,
        )

        self.comparison_text = ft.Text(
            value="Your code output will appear here...",
            color=ft.Colors.GREEN,
        )

        self.is_identical_text = ft.Text(
            value="Is identical?: no file selected",
        )

        # File Page
        self.currently_selected_file_text = ft.Text(
            value="No file selected",
            color=ft.Colors.RED
        )
        self.select_file_button = ft.TextButton(
            content="Select file",
            icon=ft.Icons.UPLOAD_FILE_ROUNDED,
        )
        self.file_selection_container = ft.Container(
            ft.Column(
                [self.currently_selected_file_text, self.select_file_button, self.is_identical_text],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            alignment=ft.Alignment.CENTER,
        )

        # Tabs
        self.tab_bar = ft.TabBar(
            tabs=[
                ft.Tab(label=titles[0], icon=tab_icons[0]),
                ft.Tab(label=titles[1], icon=tab_icons[1]),
            ]
        )
        self.tab_bar_view = ft.TabBarView(
            controls=[
                ft.Container(
                    ft.Container(
                         self.text,
                         alignment=ft.Alignment.CENTER,
                         bgcolor=ft.Colors.BLACK,
                         border_radius=10,
                         padding=10,
                    ),
                    padding=10
                ),
                ft.Container(
                    ft.Column(
                        [
                            self.file_selection_container,
                            ft.Container(
                                self.comparison_text,
                                alignment=ft.Alignment.CENTER,
                                bgcolor=ft.Colors.BLACK,
                                border_radius=10,
                                padding=10,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_AROUND
                    ),
                    padding=10,
                )
            ],
            viewport_fraction=1.0,
            height=600,
            width=400,
        )
        self.content = ft.Column(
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


