import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from pathlib import Path
from textual.app import App, ComposeResult
from textual.widgets import Input, Footer, Static, Button

from data.grabtext import TextProvider 
from calculator.wpm import TypingCalculator

class TypingPrompt(Static):
    pass

class ChangeTypingPrompt(Button):
    def __init__(self, label: str = "Change Text", variant: str = "primary", **kwargs):
        super().__init__(label=label, variant=variant, **kwargs)

class TypingApp(App):
    CSS_PATH = Path(__file__).resolve().parent.parent / "style.tcss"

    def __init__(self):
        super().__init__()
        self.calc = TypingCalculator()

    def compose(self) -> ComposeResult:
        yield TypingPrompt(id="display-prompt")
        yield Input(
            placeholder="Type here..."
        )
        yield ChangeTypingPrompt()
        yield Footer()

    def on_mount(self) -> None:
        self.provider = TextProvider(default_language="english")
        self.refresh_text_pool()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if isinstance(event.button, ChangeTypingPrompt):
            self.refresh_text_pool()

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id == "display-prompt" and event.value.strip():
            self.calc.start_timer()

    def refresh_text_pool(self) -> None:
        new_words = self.provider.generate_word_pool(count=15)
        self.query_one("#display-prompt", Static).update(new_words)

if __name__ == "__main__":
    app = TypingApp()
    app.run()