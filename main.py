from textual.app import App
from textual.widgets import Footer, Header, Input, Label

class AppTest(App):
    CSS_PATH = "styles.tcss"

    def compose(self):
        yield Header()
        yield Footer()
        yield Input()

if __name__ == "__main__":
    app = AppTest()
    app.run()