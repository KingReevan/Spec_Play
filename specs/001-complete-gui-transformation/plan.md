# Implementation Plan: GUI Transformation for Math Game

**Branch**: `001-complete-gui-transformation` | **Date**: 2026-01-17 | **Spec**: [spec.md](spec.md)  
**Input**: Feature specification from `/specs/001-complete-gui-transformation/spec.md`

## Summary

Transform the existing console-based math game into a graphical desktop application using Python's Tkinter library. The GUI will feature a minimalistic black and white design with a two-component layout: the top component displaying the math question (centered), timer (top-left corner), and score (top-right corner); the bottom component containing an input field for user answers. The application must preserve all existing game logic while providing responsive real-time updates via the GUI.

## Technical Context

**Language/Version**: Python 3.x (compatible with existing main.py)  
**Primary Dependencies**: tkinter (Python built-in), no external packages required  
**Storage**: N/A (in-memory game state only)  
**Testing**: Manual acceptance testing against spec scenarios  
**Target Platform**: Desktop (Windows, Mac, Linux with Tkinter support)  
**Project Type**: Single desktop GUI application  
**Performance Goals**: GUI updates <200ms, launch time <1 second  
**Constraints**: Black/white colors only, responsive down to 400x300px minimum window size  
**Scale/Scope**: Single-player game, simple UI with 4-5 widgets, <500 LOC total

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Status**: ✅ PASSED (Constitution template not configured - no violations detected)

The project constitution template exists but contains only placeholder content. No specific architectural principles, testing requirements, or constraints are defined in the constitution. Therefore, no constitution violations can occur at this stage. The implementation will follow standard Python best practices and Tkinter conventions.

## Project Structure

### Documentation (this feature)

```text
specs/001-complete-gui-transformation/
├── plan.md              # This file
├── research.md          # Phase 0 output (Tkinter patterns & best practices)
├── data-model.md        # Phase 1 output (GameState entity)
├── quickstart.md        # Phase 1 output (How to run the GUI game)
├── contracts/           # Phase 1 output (N/A - no APIs for desktop app)
└── checklists/
    └── requirements.md  # Already created during specify phase
```

### Source Code (repository root)

```text
.
├── main.py              # Existing console game (preserve for reference)
├── main_gui.py          # New GUI entry point
├── game_logic.py        # Extracted game logic (shared between console & GUI)
└── gui/
    ├── __init__.py
    ├── app.py           # Main Tkinter application window
    ├── components.py    # Reusable UI components (labels, input)
    └── styles.py        # Color constants and styling config
```

**Structure Decision**: Simple flat structure with a `gui/` package. The existing `main.py` will remain unchanged as a reference. Game logic (question generation, answer validation, scoring) will be extracted into `game_logic.py` to be shared between console and GUI versions. The new `main_gui.py` serves as the GUI entry point.

## Complexity Tracking

Not applicable - no constitution violations to justify.

---

# Phase 0: Research & Design Decisions

## Research Areas

### 1. Tkinter Layout Management

**Research Question**: What's the best Tkinter layout manager for our two-component design?

**Decision**: Use `pack()` geometry manager
- **Rationale**: Simple two-region layout (top frame + bottom frame) is perfect for pack()
- **Alternatives considered**: 
  - `grid()`: Overkill for simple vertical stacking
  - `place()`: Requires absolute positioning, not responsive
- **Implementation**: 
  - Top frame: pack(side=TOP, fill=BOTH, expand=True) with internal place() for corner positioning
  - Bottom frame: pack(side=BOTTOM, fill=X) for input area

### 2. Timer Implementation

**Research Question**: How to implement countdown timer that updates GUI without blocking?

**Decision**: Use `after()` method (Tkinter's built-in scheduler)
- **Rationale**: Thread-safe GUI updates, simpler than threading, built into Tkinter
- **Alternatives considered**:
  - `threading.Thread`: Current console implementation uses threads, but Tkinter isn't thread-safe
  - `asyncio`: Overkill and adds complexity
- **Implementation**: `root.after(1000, update_timer)` - schedule update_timer() every 1000ms

### 3. Input Handling

**Research Question**: How to capture Enter key press for answer submission?

**Decision**: Bind `<Return>` event to Entry widget
- **Rationale**: Standard Tkinter pattern, works across all platforms
- **Implementation**: `entry.bind('<Return>', on_submit_answer)`

### 4. Responsive Layout

**Research Question**: How to maintain corner positioning when window resizes?

**Decision**: Use `place()` with relative positioning for timer/score within top frame
- **Rationale**: Allows precise corner positioning that scales with window size
- **Implementation**: 
  - Timer: `place(relx=0.0, rely=0.0, anchor='nw')` (northwest corner)
  - Score: `place(relx=1.0, rely=0.0, anchor='ne')` (northeast corner)
  - Question: `place(relx=0.5, rely=0.5, anchor='center')` (centered)

### 5. Black & White Styling

**Research Question**: What specific color values ensure 7:1 contrast ratio?

**Decision**: Pure black text (#000000) on pure white background (#FFFFFF)
- **Rationale**: Maximum contrast (21:1), exceeds 7:1 requirement
- **Implementation**: Define constants in styles.py:
  ```python
  BG_COLOR = '#FFFFFF'
  FG_COLOR = '#000000'
  ```

## Key Patterns

### Game State Management
- Single `GameState` class tracking: current question, remaining time, score, game status
- State updates trigger GUI refresh via observer pattern (callbacks)

### Separation of Concerns
- `game_logic.py`: Pure functions for question generation and validation (no GUI code)
- `gui/app.py`: GUI lifecycle and window management
- `gui/components.py`: Reusable widget creation functions
- `main_gui.py`: Entry point that wires everything together

### Error Handling
- Input validation: Try/catch around int() conversion for user input
- Edge cases: Empty string, non-numeric input → trigger Game Over per FR-009

---

# Phase 1: Architecture & Design

## Data Model

### GameState Entity

```python
class GameState:
    """Represents the current state of a game session"""
    
    current_question: str       # e.g., "5 + 3"
    correct_answer: int         # e.g., 8
    remaining_time: int         # Countdown timer (5 to 0)
    score: int                  # Points accumulated
    is_game_over: bool          # Game status flag
    game_over_reason: str       # "timeout", "incorrect", "invalid", or None
```

**Relationships**: None (simple single entity)

**State Transitions**:
1. **Initial**: score=0, time=5, is_game_over=False, new question generated
2. **Playing**: time decrements each second, user can submit answers
3. **Correct Answer**: score increments, time resets to 5, new question generated
4. **Game Over** (via timeout/incorrect/invalid): is_game_over=True, game_over_reason set
5. **Restart**: Returns to Initial state

## Component Architecture

### 1. game_logic.py (No GUI dependencies)

```python
def generate_question() -> tuple[str, int]:
    """Generate a random math question and its answer.
    
    Returns:
        (question_text, correct_answer)
        Example: ("5 + 3", 8)
    """

def validate_answer(user_input: str, correct_answer: int) -> tuple[bool, str]:
    """Validate user input against correct answer.
    
    Returns:
        (is_valid, status)
        status: "correct", "incorrect", or "invalid"
    """
```

### 2. gui/styles.py

```python
# Colors
BG_COLOR = '#FFFFFF'  # White
FG_COLOR = '#000000'  # Black

# Fonts
QUESTION_FONT = ('Arial', 32, 'bold')
TIMER_FONT = ('Arial', 18)
SCORE_FONT = ('Arial', 18)
INPUT_FONT = ('Arial', 20)
GAMEOVER_FONT = ('Arial', 24, 'bold')

# Layout
MIN_WIDTH = 400
MIN_HEIGHT = 300
DEFAULT_WIDTH = 600
DEFAULT_HEIGHT = 400
PADDING = 20
```

### 3. gui/components.py

```python
def create_timer_label(parent) -> tk.Label:
    """Create and return timer label widget"""

def create_score_label(parent) -> tk.Label:
    """Create and return score label widget"""

def create_question_label(parent) -> tk.Label:
    """Create and return question label widget"""

def create_input_field(parent, on_submit_callback) -> tk.Entry:
    """Create and return input entry widget with Enter key binding"""

def create_restart_button(parent, on_restart_callback) -> tk.Button:
    """Create and return restart button widget"""
```

### 4. gui/app.py (Main Application)

```python
class MathGameApp:
    """Main Tkinter application for Math Game GUI"""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.game_state = GameState()
        self.setup_window()
        self.create_widgets()
        self.start_game()
    
    def setup_window(self):
        """Configure window properties (size, title, colors)"""
    
    def create_widgets(self):
        """Create and layout all UI components"""
    
    def start_game(self):
        """Initialize new game session"""
    
    def update_timer(self):
        """Decrement timer and schedule next update (via after())"""
    
    def on_submit_answer(self, event):
        """Handle Enter key press on input field"""
    
    def handle_correct_answer(self):
        """Update UI for correct answer, generate next question"""
    
    def handle_game_over(self, reason: str):
        """Display Game Over screen with final score"""
    
    def on_restart(self):
        """Reset game to initial state"""
    
    def update_display(self):
        """Refresh all UI elements to match current game_state"""
```

### 5. main_gui.py (Entry Point)

```python
import tkinter as tk
from gui.app import MathGameApp

if __name__ == "__main__":
    root = tk.Tk()
    app = MathGameApp(root)
    root.mainloop()
```

## UI Layout Specification

```
┌─────────────────────────────────────────────────────┐
│ Timer: 5               (TOP FRAME)       Score: 0   │ ← place() positioning
│                                                      │
│                                                      │
│                     5 + 3 = ?                        │ ← Centered question
│                                                      │
│                                                      │
├─────────────────────────────────────────────────────┤
│  Your Answer: [________________]                     │ ← BOTTOM FRAME
│  [Press Enter to submit]                             │ ← pack() positioning
└─────────────────────────────────────────────────────┘

Game Over Screen:
┌─────────────────────────────────────────────────────┐
│                                                      │
│                   GAME OVER                          │
│              Your Score: 12                          │
│                                                      │
│               [Restart Game]                         │
│                                                      │
└─────────────────────────────────────────────────────┘
```

## Technical Decisions Log

| Decision | Options Considered | Chosen | Rationale |
|----------|-------------------|---------|-----------|
| GUI Framework | tkinter, PyQt, Kivy | tkinter | Built-in, no dependencies, sufficient for simple UI |
| Layout Manager | pack(), grid(), place() | pack() + place() | pack() for main sections, place() for corner positioning |
| Timer Mechanism | threading, after(), asyncio | after() | Thread-safe, built-in, simpler |
| Code Organization | Single file, Multiple files | Module structure | Separation of concerns, testable game logic |
| Game Logic Sharing | Duplicate, Extract | Extract to game_logic.py | DRY principle, preserve console version |
| Entry Point | Modify main.py, New file | New main_gui.py | Preserve original console game |
| State Management | Global variables, Class | GameState class | Encapsulation, clarity |

## Success Criteria Mapping

| Success Criterion | Implementation Approach |
|-------------------|------------------------|
| SC-001: Display within 1 second | Tkinter initialization is instant, no heavy operations on startup |
| SC-002: Updates <200ms | Direct widget config updates (no rendering pipeline delay) |
| SC-003: Same question completion | Identical game logic extracted to game_logic.py |
| SC-004: Functional at 400x300px | minsize() constraint + relative positioning |
| SC-005: 7:1 contrast ratio | Pure black on white (21:1 ratio, exceeds requirement) |
| SC-006: 100% logic equivalence | game_logic.py functions identical to main.py implementation |
| SC-007: Feedback <100ms | Immediate GUI update on timer=0 or wrong answer |
| SC-008: 100+ consecutive answers | No memory leaks, simple state updates |

## Phase 1 Constitution Re-check

**Status**: ✅ PASSED (No constitution constraints defined)

The design maintains simplicity:
- No external dependencies
- Simple module structure (4 files in gui/ package)
- Standard Tkinter patterns
- No complex abstractions or patterns
- Game logic remains testable (pure functions)

---

# Phase 2: Next Steps

Run `/speckit.tasks` to generate detailed, actionable implementation tasks based on this plan.
