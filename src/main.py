import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from textual.app import App
from textual.widgets import Footer, Header, Input, Static
from data.grabtext import TextProvider

class TypingPrompt(Static):
    def on_mount(self):
        text_provider = TextProvider(default_language="english")
        word_pool = text_provider.generate_word_pool()
        self.update(word_pool)

class AppTest(App):
    CSS_PATH = Path(__file__).parent / "styles.tcss"

    def compose(self):
        yield Header()
        yield Footer()
        yield TypingPrompt()
        yield Input(
            placeholder = "Type here..."
        )

if __name__ == "__main__":
    app = AppTest()
    app.run()