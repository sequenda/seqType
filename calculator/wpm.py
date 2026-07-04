from dataclasses import dataclass
from time import time

@dataclass
class TypingStats:
    wpm: int
    raw_wpm: int
    accuracy: float
    elapsed_time: float

class TypingCalculator:
    def __init__(self):
        self.start_time = None
        self.total_chars_typed = 0
        self.correct_chars_typed = 0

    def start_timer(self) -> None:
        if self.start_time is None:
            self.start_time = time()

    def record_word(self, target_word: str, typed_word: str) -> TypingStats:
        self.start_timer()
        elapsed_time = time() - self.start_time

        # +1 for the space character
        word_len = len(target_word) + 1
        self.total_chars_typed += len(typed_word) + 1

        if typed_word == target_word:
            self.correct_chars_typed += word_len

        return self.get_current_stats(elapsed_time)

    def get_current_stats(self, elapsed_time: float) -> TypingStats:
        if elapsed_time <= 0:
            return TypingStats(wpm=0, raw_wpm=0, accuracy=100.0, elapsed_time=0.0)

        minutes = elapsed_time / 60

        wpm = round((self.correct_chars_typed / 5) / minutes)
        raw_wpm = round((self.total_chars_typed / 5) / minutes)
        
        accuracy = (
            (self.correct_chars_typed / self.total_chars_typed) * 100 
            if self.total_chars_typed > 0 else 100.0
        )

        return TypingStats(
            wpm=wpm, 
            raw_wpm=raw_wpm, 
            accuracy=round(accuracy, 1), 
            elapsed_time=round(elapsed_time, 2)
        )