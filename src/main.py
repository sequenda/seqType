import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from pathlib import Path
from textual.app import App, ComposeResult
from textual.widgets import Input, Footer, Static, Button

from data.grabtext import TextProvider 
from calculator.wpm import TypingCalculator

class StatsDisplay(Static):
    pass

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
        self.current_words = []
        self.current_word_index = 0

    def compose(self) -> ComposeResult:
        yield StatsDisplay("WPM: 0 | Raw WPM: 0 | Accuracy: 100.0% | Time: 0.0s", id="stats-display")
        yield TypingPrompt(id="display-prompt")
        yield Input(
            placeholder="Type here...",
            id="typing-input"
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
        if event.input.id == "typing-input" and event.value:
            self.calc.start_timer()
            
            # Check for space character to denote word completion
            if event.value.endswith(" "):
                typed_word = event.value.strip()
                if self.current_word_index < len(self.current_words):
                    target_word = self.current_words[self.current_word_index]
                    stats = self.calc.record_word(target_word, typed_word)
                    
                    self.update_stats_display(stats)
                    
                    if typed_word == target_word:
                        self.current_word_index += 1
                        
                        # Clear input
                        event.input.value = ""
                        
                        self.update_prompt_display()
                        
                        if self.current_word_index >= len(self.current_words):
                            # Done with this batch, get a new one
                            self.refresh_text_pool()
                    else:
                        # Incorrect word. Remove the space so they can fix it.
                        event.input.value = event.value[:-1]

    def update_stats_display(self, stats):
        stats_widget = self.query_one("#stats-display", Static)
        stats_widget.update(f"WPM: {stats.wpm} | Raw WPM: {stats.raw_wpm} | Accuracy: {stats.accuracy}% | Time: {stats.elapsed_time}s")

    def update_prompt_display(self):
        prompt_widget = self.query_one("#display-prompt", Static)
        
        display_text = []
        for i, word in enumerate(self.current_words):
            if i < self.current_word_index:
                # typed
                display_text.append(f"[dim]{word}[/dim]")
            elif i == self.current_word_index:
                # current
                display_text.append(f"[bold underline]{word}[/bold underline]")
            else:
                # future
                display_text.append(word)
                
        prompt_widget.update(" ".join(display_text))

    def refresh_text_pool(self) -> None:
        new_words_str = self.provider.generate_word_pool(count=15)
        if new_words_str:
            self.current_words = new_words_str.split()
        else:
            self.current_words = ["error", "loading", "words"]
            
        self.current_word_index = 0
        self.calc = TypingCalculator() # Reset stats for new batch
        self.update_prompt_display()
        
        try:
            stats_widget = self.query_one("#stats-display", Static)
            stats_widget.update("WPM: 0 | Raw WPM: 0 | Accuracy: 100.0% | Time: 0.0s")
        except Exception:
            pass # Not mounted yet
            
        try:
            input_widget = self.query_one("#typing-input", Input)
            input_widget.value = ""
        except Exception:
            pass # Not mounted yet

if __name__ == "__main__":
    app = TypingApp()
    app.run()