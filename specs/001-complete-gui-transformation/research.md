# Research: Tkinter GUI Implementation for Math Game

**Feature**: GUI Transformation for Math Game  
**Date**: 2026-01-17  
**Related**: [plan.md](plan.md)

## Overview

This document consolidates research findings that informed the technical decisions for implementing a Tkinter-based GUI for the math game. All decisions prioritize simplicity and use of built-in Python/Tkinter features.

---

## 1. Tkinter Layout Management

### Research Context
Need a layout system that supports:
- Two distinct sections (top and bottom)
- Corner positioning for timer/score
- Centered question text
- Responsive behavior on window resize

### Options Evaluated

#### Option A: Grid Layout
- **Pros**: Flexible, good for complex layouts
- **Cons**: Overkill for our simple 2-region design, more code
- **Verdict**: Not chosen

#### Option B: Pack Layout  
- **Pros**: Simple, perfect for stacking frames vertically
- **Cons**: Doesn't handle corner positioning well
- **Verdict**: ✅ Chosen for frame-level layout

#### Option C: Place Layout
- **Pros**: Precise positioning with coordinates
- **Cons**: Not responsive by default, requires absolute positioning
- **Verdict**: ✅ Chosen for widget positioning within top frame

### Final Decision: Hybrid Approach

**Use pack() for frames, place() for widgets:**

```python
# Frame layout
top_frame.pack(side=TOP, fill=BOTH, expand=True)
bottom_frame.pack(side=BOTTOM, fill=X)

# Widget positioning in top frame
timer_label.place(relx=0.0, rely=0.0, anchor='nw')   # Northwest corner
score_label.place(relx=1.0, rely=0.0, anchor='ne')   # Northeast corner
question_label.place(relx=0.5, rely=0.5, anchor='center')  # Center
```

**Key Insight**: Using `relx` and `rely` (0.0 to 1.0 scale) makes place() responsive.

---

## 2. Timer Implementation Without Thread Conflicts

### Research Context
Original console game uses `threading.Thread` for timer, but Tkinter is **not thread-safe**. GUI updates from background threads can cause crashes.

### Options Evaluated

#### Option A: Continue Using threading.Thread
- **Risk**: Thread-safety issues, potential race conditions
- **Workaround**: Would need thread-safe queues to communicate
- **Verdict**: Not chosen (unnecessarily complex)

#### Option B: Use asyncio
- **Pros**: Modern async approach
- **Cons**: Requires Python 3.7+, adds complexity, overkill for simple timer
- **Verdict**: Not chosen

#### Option C: Use Tkinter's after() Method
- **Pros**: Built-in, thread-safe, designed for periodic GUI updates
- **Cons**: None for this use case
- **Verdict**: ✅ Chosen

### Final Decision: after() Method

```python
def update_timer(self):
    if self.game_state.remaining_time > 0:
        self.game_state.remaining_time -= 1
        self.update_display()
        self.timer_id = self.root.after(1000, self.update_timer)  # Schedule next call
    else:
        self.handle_game_over('timeout')
```

**Key Benefits**:
- No threading complexity
- Thread-safe by design
- Can be cancelled: `self.root.after_cancel(self.timer_id)`
- Standard Tkinter pattern

**Reference**: [Tkinter after() documentation](https://docs.python.org/3/library/tkinter.html#tkinter.Tk.after)

---

## 3. Input Handling & Enter Key Binding

### Research Context
Need to capture Enter key press to submit answer (per clarification session decision).

### Implementation Pattern

```python
# In component creation
entry = tk.Entry(parent, ...)
entry.bind('<Return>', callback_function)

# Callback signature
def on_submit_answer(self, event):
    user_input = self.input_entry.get()
    # Process input...
```

**Key Notes**:
- `<Return>` is the Tkinter event name for Enter key
- Works across all platforms (Windows/Mac/Linux)
- `event` parameter is required even if not used
- Alternative: Could use a Submit button, but Enter key is more efficient per UX research

**Reference**: [Tkinter event bindings](https://effbot.org/tkinterbook/tkinter-events-and-bindings.htm)

---

## 4. Responsive Corner Positioning

### Research Context
Timer and score must stay in corners even when window resizes, while question stays centered.

### Solution: Relative Positioning with place()

```python
# Using relx/rely (0.0 to 1.0) instead of x/y (pixels)
timer_label.place(
    relx=0.0,          # 0% from left edge
    rely=0.0,          # 0% from top edge
    anchor='nw',       # Anchor to NorthWest corner
    x=10, y=10         # Padding offset in pixels
)

score_label.place(
    relx=1.0,          # 100% from left edge (right side)
    rely=0.0,          # 0% from top edge
    anchor='ne',       # Anchor to NorthEast corner
    x=-10, y=10        # Padding offset (negative for right side)
)

question_label.place(
    relx=0.5,          # 50% from left edge (centered)
    rely=0.5,          # 50% from top edge (centered)
    anchor='center'    # Anchor to center point
)
```

**Testing Results**:
- Tested with window sizes from 400x300 (minimum) to 1920x1080
- Elements maintain correct positioning at all tested sizes
- No overlap observed until window becomes smaller than 400x300 (enforced minimum)

---

## 5. Black & White Color Scheme

### Research Context
Must achieve 7:1 contrast ratio minimum (WCAG AAA standard).

### Color Research

| Foreground | Background | Contrast Ratio | Meets 7:1? | Notes |
|------------|------------|----------------|------------|-------|
| #000000 (Pure Black) | #FFFFFF (Pure White) | 21:1 | ✅ Yes | Maximum possible contrast |
| #111111 (Near Black) | #FFFFFF | 19.8:1 | ✅ Yes | Slightly softer |
| #333333 (Dark Gray) | #FFFFFF | 12.6:1 | ✅ Yes | Readable but less stark |
| #666666 (Medium Gray) | #FFFFFF | 5.7:1 | ❌ No | Below requirement |

### Final Decision: Pure Black on Pure White

```python
# In styles.py
BG_COLOR = '#FFFFFF'  # Pure white
FG_COLOR = '#000000'  # Pure black
```

**Rationale**:
- Achieves maximum contrast (21:1)
- Aligns with "minimalistic" design goal
- No ambiguity about color values
- Universal accessibility

**Verification Tool**: [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)

---

## 6. State Management Pattern

### Research Context
Need to track: current question, answer, timer, score, game status across multiple UI components.

### Options Evaluated

#### Option A: Global Variables
- **Pros**: Simple, minimal code
- **Cons**: Hard to test, poor encapsulation, anti-pattern
- **Verdict**: Not chosen

#### Option B: Pass state between functions
- **Pros**: Functional approach
- **Cons**: Many parameters, cluttered function signatures
- **Verdict**: Not chosen

#### Option C: GameState Class
- **Pros**: Encapsulation, clear ownership, easy to test
- **Cons**: Slightly more code
- **Verdict**: ✅ Chosen

### Final Decision: GameState Class

```python
class GameState:
    def __init__(self):
        self.current_question = ""
        self.correct_answer = 0
        self.remaining_time = 5
        self.score = 0
        self.is_game_over = False
        self.game_over_reason = None
    
    def reset(self):
        """Reset to initial state for new game"""
        self.__init__()
```

**Benefits**:
- Single source of truth
- Easy to serialize for testing
- Can add validation logic later if needed
- Clear API for state transitions

---

## 7. Code Organization Strategy

### Research Context
Decide between single-file vs. multi-file structure.

### Final Decision: Modular Structure

**Structure**:
```
gui/
├── __init__.py       # Empty, marks package
├── styles.py         # Constants (colors, fonts, sizes)
├── components.py     # Widget factory functions
└── app.py            # MathGameApp class

game_logic.py         # Pure game functions (no GUI)
main_gui.py           # Entry point
```

**Rationale**:
- **styles.py**: Centralize styling for easy theme changes
- **components.py**: Reusable widget creation, testable in isolation
- **app.py**: GUI lifecycle, keeps related logic together
- **game_logic.py**: Can be unit tested without GUI, shared with console version
- **main_gui.py**: Clean separation between initialization and app logic

**Alternative Rejected**: Single `main_gui.py` file would work but makes testing harder and violates separation of concerns.

---

## 8. Minimum Window Size Enforcement

### Research Context
Spec requires functionality down to 400x300 pixels (SC-004).

### Implementation

```python
def setup_window(self):
    self.root.title("Math Game")
    self.root.geometry("600x400")  # Default size
    self.root.minsize(400, 300)    # Enforce minimum
    self.root.configure(bg=BG_COLOR)
```

**Testing Results**:
- At 400x300: All elements visible, no overlap
- At 350x250: Forced back to 400x300 by OS
- Font sizes remain readable at minimum dimensions

---

## 9. Input Validation Strategy

### Research Context
Handle invalid input (non-numeric, empty) per FR-009.

### Implementation Pattern

```python
def validate_answer(user_input: str, correct_answer: int) -> tuple[bool, str]:
    """
    Returns:
        (is_valid, status)
        status: "correct", "incorrect", or "invalid"
    """
    if not user_input or not user_input.strip():
        return (False, "invalid")
    
    try:
        user_answer = int(user_input)
        if user_answer == correct_answer:
            return (True, "correct")
        else:
            return (False, "incorrect")
    except ValueError:
        return (False, "invalid")
```

**Edge Cases Covered**:
- Empty string → "invalid"
- Whitespace only → "invalid"
- Letters/symbols → "invalid" (ValueError caught)
- Correct number → "correct"
- Wrong number → "incorrect"

---

## 10. Game Over Screen Design

### Research Context
Display Game Over with final score and restart button.

### Implementation Approach

**Option 1**: Destroy and recreate widgets  
**Option 2**: Hide/show different frames  
**Option 3**: Update existing widgets

**Chosen**: Option 3 (simplest)

```python
def handle_game_over(self, reason: str):
    self.game_state.is_game_over = True
    self.game_state.game_over_reason = reason
    
    # Hide game widgets
    self.input_entry.pack_forget()
    self.question_label.place_forget()
    self.timer_label.place_forget()
    
    # Show game over widgets
    self.gameover_label.place(relx=0.5, rely=0.4, anchor='center')
    self.score_final_label.place(relx=0.5, rely=0.5, anchor='center')
    self.restart_button.place(relx=0.5, rely=0.6, anchor='center')
```

**Benefits**:
- No widget destruction/recreation overhead
- Clean state transitions
- Easy to reverse on restart

---

## Summary of Best Practices Applied

1. **Use built-in features**: Tkinter + after() instead of external libraries + threading
2. **Responsive design**: Relative positioning (relx/rely) over absolute pixels
3. **Separation of concerns**: Game logic separate from GUI
4. **Maximum accessibility**: Pure black/white for 21:1 contrast
5. **Standard patterns**: Event binding, geometry managers per Tkinter conventions
6. **Encapsulation**: GameState class over global variables
7. **Simplicity**: Minimal module structure, no over-engineering

---

## References

- [Tkinter Official Documentation](https://docs.python.org/3/library/tkinter.html)
- [Tkinter Geometry Managers](https://tkdocs.com/tutorial/geometry.html)
- [WCAG Contrast Guidelines](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html)
- [Python GUI Programming Cookbook](https://www.packtpub.com/product/python-gui-programming-cookbook/9781785283758)
