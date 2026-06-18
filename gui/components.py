"""Reusable UI components for Math Game GUI."""

import tkinter as tk
from gui import styles


def create_timer_label(parent):
    """Create timer label for top-left corner display.
    
    Args:
        parent: Parent widget/frame
        
    Returns:
        tk.Label configured for timer display
    """
    return tk.Label(
        parent,
        text="5",
        font=styles.TIMER_FONT,
        bg=styles.BG_COLOR,
        fg=styles.FG_COLOR
    )


def create_score_label(parent):
    """Create score label for top-right corner display.
    
    Args:
        parent: Parent widget/frame
        
    Returns:
        tk.Label configured for score display
    """
    return tk.Label(
        parent,
        text="Score: 0",
        font=styles.SCORE_FONT,
        bg=styles.BG_COLOR,
        fg=styles.FG_COLOR
    )


def create_question_label(parent):
    """Create question label for center display.
    
    Args:
        parent: Parent widget/frame
        
    Returns:
        tk.Label configured for question display
    """
    return tk.Label(
        parent,
        text="",
        font=styles.QUESTION_FONT,
        bg=styles.BG_COLOR,
        fg=styles.FG_COLOR
    )


def create_input_field(parent, submit_callback):
    """Create input field for answer entry with Enter key binding.
    
    Args:
        parent: Parent widget/frame
        submit_callback: Function to call on Enter key press
        
    Returns:
        tk.Entry configured for answer input
    """
    entry = tk.Entry(
        parent,
        font=styles.INPUT_FONT,
        bg=styles.BG_COLOR,
        fg=styles.FG_COLOR,
        insertbackground=styles.FG_COLOR,  # Cursor color
        justify='center'
    )
    entry.bind('<Return>', submit_callback)
    return entry


def create_restart_button(parent, restart_callback):
    """Create restart button for Game Over screen.
    
    Args:
        parent: Parent widget/frame
        restart_callback: Function to call on button click
        
    Returns:
        tk.Button configured for restart action
    """
    return tk.Button(
        parent,
        text="Restart",
        font=styles.INPUT_FONT,
        bg=styles.BG_COLOR,
        fg=styles.FG_COLOR,
        command=restart_callback,
        relief='solid',
        borderwidth=2,
        padx=20,
        pady=10
    )
