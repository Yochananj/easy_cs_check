import os
import subprocess

import flet as ft
import platformdirs

from src.InputTextOrSelectFile import InputTextOrSelectFile
from src.ScriptOutput import OutputAndComparison

FILES_FOLDER = platformdirs.user_data_dir("easy_cs_checker")

INPUT_TEXT_PATH = os.path.join(FILES_FOLDER, "input.txt")
OUTPUT_PATH = os.path.join(FILES_FOLDER, "output.txt")
CODE_TEXT_PATH = os.path.join(FILES_FOLDER, "code.py")

PATHS = [
    INPUT_TEXT_PATH,
    OUTPUT_PATH,
    CODE_TEXT_PATH
]

os.makedirs(FILES_FOLDER, exist_ok=True)
for path in PATHS:
    if not os.path.exists(path):
        open(path, "x").close()
    else:
        open(path, "w").close()

class Main:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.window.height = 755
        self.page.window.width = 1300

        self.code_tabs = InputTextOrSelectFile(
            titles=["Input code as text", "Input code from file"],
            tab_icons=[ft.Icons.CODE_ROUNDED, ft.Icons.UPLOAD_FILE_ROUNDED],
            text_box_label="Code",
            allowed_file_extension="py",
            text_box_file_path=CODE_TEXT_PATH,
            file_dialog_title="Select python file to run as script:"
        )

        self.input_tabs = InputTextOrSelectFile(
            titles=["Input as text", "Input from file"],
            tab_icons=[ft.Icons.TEXT_SNIPPET, ft.Icons.UPLOAD_FILE_ROUNDED],
            text_box_label="Input",
            allowed_file_extension="txt",
            text_box_file_path=INPUT_TEXT_PATH,
            file_dialog_title="Select text file to input to script:"
        )

        self.output_tabs = OutputAndComparison(
            titles=["Output", "Output with comparison"],
            tab_icons=[ft.Icons.OUTPUT_ROUNDED, ft.Icons.COMPARE_ROUNDED],
            allowed_file_extension="txt",
            file_dialog_title="Select text file to compare outputs:"
        )


        self.page.add(
            ft.Row(
                [
                    ft.Container(self.code_tabs,
                                 alignment=ft.Alignment.CENTER,
                                 bgcolor=ft.Colors.LIME,
                                 border_radius=10,
                                 padding=10,
                                 ),
                    ft.Container(self.input_tabs,
                                 alignment=ft.Alignment.CENTER,
                                 bgcolor=ft.Colors.BLUE_100,
                                 border_radius=10,
                                 padding=10,
                                 ),
                    ft.Container(self.output_tabs,
                                 alignment=ft.Alignment.CENTER,
                                 bgcolor=ft.Colors.RED_100,
                                 border_radius=10,
                                 padding=10,
                                 ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
            )
        )


        run_button = ft.FloatingActionButton(
            content = ft.Text("Run"),
            icon = ft.Icons.PLAY_ARROW_ROUNDED,
            on_click = lambda: self.on_run_button_click()
        )

        self.page.floating_action_button = run_button
        self.page.update()


    def on_run_button_click(self):
        code_path = self.code_tabs.get_file_path()
        input_path = self.input_tabs.get_file_path()

        output = self.handle_python_execution(code_path, input_path)
        if output is None:
            self.output_tabs.text.value = "Error while executing..."
            self.output_tabs.comparison_text.value = "Error while executing..."

            self.output_tabs.text.color = ft.Colors.RED
            self.output_tabs.comparison_text.color = ft.Colors.RED

            self.page.update()
            return
        self.output_tabs.text.value = output
        self.output_tabs.comparison_text.value = output
        if self.output_tabs.selected_index == 1:
            is_identical = self.compare_with_diffmerge(self.output_tabs.selected_file_path)
            if is_identical:
                self.output_tabs.is_identical_text.value = "Output is identical"
                self.output_tabs.is_identical_text.color = ft.Colors.GREEN
            else:
                self.output_tabs.is_identical_text.value = "Output is not identical"
                self.output_tabs.is_identical_text.color = ft.Colors.RED
        self.page.update()



    def handle_python_execution(self, code_path: str, python_input_file_path: str):
        with open(python_input_file_path, "r") as file:
            content = file.read()
        try:
            result = subprocess.run(["python3", code_path], input=content, check=True, capture_output=True, text=True).stdout
        except subprocess.CalledProcessError as e:
            self.page.show_dialog(error_alert(f"Error while executing: {e}", self.page))
            print("Error while executing")
            return None
        with open(OUTPUT_PATH, "w") as file:
            file.write(result)

        return result

    def compare_with_diffmerge(self, comparison_file_path: str) -> bool:
        proc = subprocess.run(
            ["diffmerge", "--diff=/dev/null", OUTPUT_PATH, comparison_file_path],
            capture_output=True,
            text=True,
        )
        return proc.returncode == 0



def error_alert(error_message: str, page: ft.Page):
    return ft.AlertDialog(
        title=ft.Row([ft.Icon(ft.Icons.CLOSE_ROUNDED, color=ft.Colors.RED), ft.Text("Error", color=ft.Colors.RED)]),
        content=ft.Text(error_message, color=ft.Colors.RED),
        bgcolor=ft.Colors.RED_100,
        shape=ft.ContinuousRectangleBorder(radius=10),
        actions=[
            ft.TextButton(ft.Text("OK", color=ft.Colors.RED), on_click=lambda e: page.pop_dialog())
        ]
    )


def main(page: ft.Page):
    Main(page)

ft.run(main)
