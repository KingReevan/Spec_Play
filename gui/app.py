"""Main Tkinter application window for Math Game GUI."""

import tkinter as tk
from gui import styles
from gui import components
from game_logic import generate_question, validate_answer


class GameState:
    """Represents the current state of a math game session."""
    
    def __init__(self):
        """Initialize a new game session with default values."""
        self.current_question = ""
        self.correct_answer = 0
        self.remaining_time = 5
        self.score = 0
        self.is_game_over = False
        self.game_over_reason = None
    
    def reset(self):
        """Reset the game state to initial values for a new game."""
        self.__init__()
    
    def increment_score(self):
        """Increment score by 1 point (called on correct answer)."""
        self.score += 1
    
    def decrement_timer(self):
        """Decrease remaining time by 1 second."""
        self.remaining_time -= 1
    
    def reset_timer(self):
        """Reset timer to 5 seconds (called after correct answer)."""
        self.remaining_time = 5
    
    def set_game_over(self, reason):
        """Mark game as over with specified reason.
        
        Args:
            reason: One of "timeout", "incorrect", or "invalid"
        """
        self.is_game_over = True
        self.game_over_reason = reason


class MathGameApp:
    """Main Tkinter application for Math Game GUI."""
    
    def __init__(self, root: tk.Tk):
        """Initialize the Math Game application.
        
        Args:
            root: The Tkinter root window
        """
        self.root = root
        self.game_state = GameState()
        self.timer_id = None
        
        # Setup window and create widgets
        self.setup_window()
        self.create_widgets()
        self.start_game()
    
    def setup_window(self):
        """Configure the main window properties."""
        self.root.title("Math Game")
        self.root.geometry(f"{styles.DEFAULT_WIDTH}x{styles.DEFAULT_HEIGHT}")
        self.root.minsize(styles.MIN_WIDTH, styles.MIN_HEIGHT)
        self.root.configure(bg=styles.BG_COLOR)
    
    def create_widgets(self):
        """Create and position all GUI widgets."""
        # Create main frames using pack layout
        self.top_frame = tk.Frame(self.root, bg=styles.BG_COLOR)
        self.top_frame.pack(fill='both', expand=True)
        
        self.bottom_frame = tk.Frame(self.root, bg=styles.BG_COLOR)
        self.bottom_frame.pack(fill='x', pady=styles.PADDING)
        
        # Create game widgets
        self.timer_label = components.create_timer_label(self.top_frame)
        self.score_label = components.create_score_label(self.top_frame)
        self.question_label = components.create_question_label(self.top_frame)
        self.input_entry = components.create_input_field(self.bottom_frame, self.on_submit_answer)
        
        # Position widgets using place for corners/center
        self.timer_label.place(relx=0.0, rely=0.0, anchor='nw', x=styles.PADDING, y=styles.PADDING)
        self.score_label.place(relx=1.0, rely=0.0, anchor='ne', x=-styles.PADDING, y=styles.PADDING)
        self.question_label.place(relx=0.5, rely=0.5, anchor='center')
        
        # Pack input field in bottom frame
        self.input_entry.pack(pady=10)
        
        # Create Game Over widgets (hidden initially)
        self.gameover_label = tk.Label(
            self.top_frame,
            text="GAME OVER",
            font=styles.GAMEOVER_FONT,
            bg=styles.BG_COLOR,
            fg=styles.FG_COLOR
        )
        self.score_final_label = tk.Label(
            self.top_frame,
            text="",
            font=styles.SCORE_FONT,
            bg=styles.BG_COLOR,
            fg=styles.FG_COLOR
        )
        self.restart_button = components.create_restart_button(self.bottom_frame, self.on_restart)
        
        # Hide Game Over widgets initially
        self.gameover_label.place_forget()
        self.score_final_label.place_forget()
        self.restart_button.pack_forget()
    
    def start_game(self):
        """Initialize a new game session."""
        self.game_state.reset()
        question_text, answer = generate_question()
        self.game_state.current_question = question_text
        self.game_state.correct_answer = answer
        self.update_display()
        self.update_timer()
        self.input_entry.focus_set()
    
    def update_display(self):
        """Refresh all labels with current game state values."""
        self.timer_label.config(text=str(self.game_state.remaining_time))
        self.score_label.config(text=f"Score: {self.game_state.score}")
        self.question_label.config(text=self.game_state.current_question)
    
    def update_timer(self):
        """Countdown timer using after() method for GUI-safe updates."""
        if self.game_state.is_game_over:
            return
        
        if self.game_state.remaining_time <= 0:
            self.handle_game_over("timeout")
            return
        
        self.game_state.decrement_timer()
        self.update_display()
        self.timer_id = self.root.after(1000, self.update_timer)
    
    def on_submit_answer(self, event):
        """Handle Enter key press to submit answer.
        
        Args:
            event: Tkinter event object
        """
        if self.game_state.is_game_over:
            return
        
        user_input = self.input_entry.get().strip()
        is_valid, status = validate_answer(user_input, self.game_state.correct_answer)
        
        if status == "correct":
            self.handle_correct_answer()
        elif status == "incorrect":
            self.handle_game_over("incorrect")
        else:  # invalid
            self.handle_game_over("invalid")
    
    def handle_correct_answer(self):
        """Process correct answer: increment score, reset timer, new question."""
        self.game_state.increment_score()
        self.game_state.reset_timer()
        
        question_text, answer = generate_question()
        self.game_state.current_question = question_text
        self.game_state.correct_answer = answer
        
        self.input_entry.delete(0, 'end')
        self.update_display()
    
    def handle_game_over(self, reason):
        """Display Game Over screen with final score and restart button.
        
        Args:
            reason: One of "timeout", "incorrect", or "invalid"
        """
        self.game_state.set_game_over(reason)
        
        # Cancel timer
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        
        # Hide game widgets
        self.timer_label.place_forget()
        self.score_label.place_forget()
        self.question_label.place_forget()
        self.input_entry.pack_forget()
        
        # Show Game Over widgets
        self.gameover_label.place(relx=0.5, rely=0.4, anchor='center')
        self.score_final_label.config(text=f"Your Score: {self.game_state.score}")
        self.score_final_label.place(relx=0.5, rely=0.55, anchor='center')
        self.restart_button.pack(pady=20)
    
    def on_restart(self):
        """Restart the game after Game Over."""
        # Hide Game Over widgets
        self.gameover_label.place_forget()
        self.score_final_label.place_forget()
        self.restart_button.pack_forget()
        
        # Show game widgets
        self.timer_label.place(relx=0.0, rely=0.0, anchor='nw', x=styles.PADDING, y=styles.PADDING)
        self.score_label.place(relx=1.0, rely=0.0, anchor='ne', x=-styles.PADDING, y=styles.PADDING)
        self.question_label.place(relx=0.5, rely=0.5, anchor='center')
        self.input_entry.pack(pady=10)
        
        # Clear input and restart game
        self.input_entry.delete(0, 'end')
        self.start_game()
