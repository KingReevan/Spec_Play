# Data Model: Math Game GUI

**Feature**: GUI Transformation for Math Game  
**Date**: 2026-01-17  
**Related**: [plan.md](plan.md)

## Overview

This document defines the data structures and state management for the Math Game GUI application. The model is intentionally simple, consisting of a single entity that represents the game session state.

---

## GameState Entity

The central data structure that tracks all game session information.

### Structure

```python
class GameState:
    """Represents the current state of a math game session.
    
    This class encapsulates all game state in a single object,
    making it easy to reset, test, and serialize if needed.
    """
    
    def __init__(self):
        """Initialize a new game session with default values."""
        self.current_question: str = ""         # The question text (e.g., "5 + 3 = ?")
        self.correct_answer: int = 0            # The correct answer to current question
        self.remaining_time: int = 5            # Countdown timer in seconds
        self.score: int = 0                     # Player's accumulated score
        self.is_game_over: bool = False         # Whether game has ended
        self.game_over_reason: str | None = None  # "timeout", "incorrect", "invalid", or None
    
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
    
    def set_game_over(self, reason: str):
        """Mark game as over with specified reason.
        
        Args:
            reason: One of "timeout", "incorrect", or "invalid"
        """
        self.is_game_over = True
        self.game_over_reason = reason
```

### Field Descriptions

| Field | Type | Description | Valid Values |
|-------|------|-------------|--------------|
| `current_question` | str | The math question displayed to user | Format: "X op Y = ?" where op is +, -, or * |
| `correct_answer` | int | The correct numerical answer | Any integer (typically 0-100) |
| `remaining_time` | int | Seconds remaining for current question | 0 to 5 |
| `score` | int | Total points accumulated | 0 to unbounded (increments by 1) |
| `is_game_over` | bool | Whether game has ended | `True` or `False` |
| `game_over_reason` | str\|None | Why game ended | `"timeout"`, `"incorrect"`, `"invalid"`, or `None` |

---

## State Transitions

The game follows a clear state machine with defined transitions.

### State Diagram

```
┌─────────┐
│ Initial │ (score=0, time=5, is_game_over=False)
└────┬────┘
     │
     ▼
┌─────────┐
│ Playing │ (User can submit answers, timer counting down)
└────┬────┘
     │
     ├──[Correct Answer]──────────┐
     │                            │
     │                            ▼
     │                    ┌───────────────┐
     │                    │ Handle Correct│ (score++, time=5, new question)
     │                    └───────┬───────┘
     │                            │
     │                            ▼
     │                    [Loop back to Playing]
     │
     ├──[Incorrect Answer]────────┐
     ├──[Invalid Input]────────────┼──────────┐
     ├──[Time Expires (0)]─────────┘          │
     │                                        │
     │                                        ▼
     │                                 ┌─────────────┐
     │                                 │  Game Over  │ (is_game_over=True)
     │                                 └──────┬──────┘
     │                                        │
     │                                        │
     └───────────[Restart Button]─────────────┘
                                              │
                                              ▼
                                        [Reset to Initial]
```

### Transition Rules

1. **Initial → Playing**
   - Trigger: Game starts (app initialization or restart)
   - Actions: Generate first question, start timer

2. **Playing → Handle Correct**
   - Trigger: User enters correct answer and presses Enter
   - Actions: `increment_score()`, `reset_timer()`, generate new question
   - Next State: Return to Playing

3. **Playing → Game Over (Incorrect)**
   - Trigger: User enters wrong numeric answer
   - Actions: `set_game_over("incorrect")`
   - Next State: Game Over

4. **Playing → Game Over (Invalid)**
   - Trigger: User enters non-numeric input or empty string
   - Actions: `set_game_over("invalid")`
   - Next State: Game Over

5. **Playing → Game Over (Timeout)**
   - Trigger: Timer reaches 0 before answer submitted
   - Actions: `set_game_over("timeout")`
   - Next State: Game Over

6. **Game Over → Initial**
   - Trigger: User clicks Restart button
   - Actions: `reset()`
   - Next State: Initial (loops back to Playing)

---

## Data Validation Rules

### Question Format
- **Pattern**: `"{operand1} {operator} {operand2} = ?"`
- **Operand Range**: 1 to 10 (inclusive)
- **Operators**: `+`, `-`, `*`
- **Example**: `"7 * 3 = ?"`

### Answer Validation
- **Valid**: Any integer that matches `correct_answer`
- **Invalid**: Empty string, whitespace-only, non-numeric characters
- **Incorrect**: Numeric but doesn't match `correct_answer`

### Timer Range
- **Initial**: Always 5 seconds
- **During Play**: Decrements from 5 to 0
- **Game Over**: Stops at 0 (no negative values)

### Score Range
- **Initial**: Always 0
- **Maximum**: No upper limit (spec SC-008 requires handling 100+ consecutive answers)
- **Increment**: Always +1 per correct answer (never decreases)

---

## Relationships

**None** - This is a single-entity model with no relationships.

The GameState is self-contained and does not reference other entities. This simplicity is intentional and appropriate for the scope of this application.

---

## Data Persistence

**None** - All data is in-memory only.

- State exists only during application runtime
- Closing application loses all game history
- No database, file storage, or serialization required
- This aligns with spec requirement (FR: no leaderboards, no history)

---

## Example State Snapshots

### Snapshot 1: Game Start
```python
{
    "current_question": "5 + 3 = ?",
    "correct_answer": 8,
    "remaining_time": 5,
    "score": 0,
    "is_game_over": False,
    "game_over_reason": None
}
```

### Snapshot 2: After 2 Correct Answers
```python
{
    "current_question": "9 - 4 = ?",
    "correct_answer": 5,
    "remaining_time": 5,  # Reset after last correct answer
    "score": 2,
    "is_game_over": False,
    "game_over_reason": None
}
```

### Snapshot 3: Timer Running Out
```python
{
    "current_question": "6 * 7 = ?",
    "correct_answer": 42,
    "remaining_time": 1,  # Only 1 second left
    "score": 5,
    "is_game_over": False,
    "game_over_reason": None
}
```

### Snapshot 4: Game Over (Timeout)
```python
{
    "current_question": "6 * 7 = ?",  # Last question shown
    "correct_answer": 42,
    "remaining_time": 0,
    "score": 5,  # Final score
    "is_game_over": True,
    "game_over_reason": "timeout"
}
```

### Snapshot 5: Game Over (Incorrect Answer)
```python
{
    "current_question": "8 + 2 = ?",
    "correct_answer": 10,
    "remaining_time": 3,  # Still had time left
    "score": 12,  # Final score
    "is_game_over": True,
    "game_over_reason": "incorrect"  # User entered wrong number
}
```

---

## Usage in Application

### Initialization
```python
# In MathGameApp.__init__()
self.game_state = GameState()
```

### Correct Answer Flow
```python
def handle_correct_answer(self):
    self.game_state.increment_score()
    self.game_state.reset_timer()
    new_q, new_a = generate_question()
    self.game_state.current_question = new_q
    self.game_state.correct_answer = new_a
    self.update_display()
```

### Timer Update Flow
```python
def update_timer(self):
    if self.game_state.is_game_over:
        return
    
    self.game_state.decrement_timer()
    
    if self.game_state.remaining_time <= 0:
        self.handle_game_over("timeout")
    else:
        self.update_display()
        self.timer_id = self.root.after(1000, self.update_timer)
```

### Restart Flow
```python
def on_restart(self):
    self.game_state.reset()
    self.start_game()
```

---

## Testing Considerations

### Unit Test Scenarios

1. **Initialization**
   - Verify default values
   - Ensure `is_game_over = False`

2. **Score Increment**
   - Start at 0, increment to 1, 2, 3...
   - Verify score never decreases

3. **Timer Decrement**
   - Start at 5, decrement to 0
   - Verify doesn't go negative

4. **State Transitions**
   - Test each transition path
   - Verify `game_over_reason` set correctly

5. **Reset**
   - After Game Over, reset returns to initial state
   - All fields back to defaults

### Integration Test Scenarios

1. **Full Game Play**
   - Play through 10 correct answers
   - Verify score increments correctly
   - Verify timer resets after each correct answer

2. **Timeout Scenario**
   - Wait for timer to expire
   - Verify `game_over_reason = "timeout"`
   - Verify final score preserved

3. **Incorrect Answer Scenario**
   - Submit wrong answer
   - Verify `game_over_reason = "incorrect"`

4. **Restart Scenario**
   - Play game, reach Game Over, click Restart
   - Verify fresh state

---

## Design Rationale

### Why a Class Instead of Functions?

**Encapsulation**: All related state grouped together  
**Testability**: Easy to instantiate and assert on  
**Clarity**: Clear ownership of state  
**Extensibility**: Easy to add methods if needed (e.g., `to_dict()` for serialization)

### Why No Separation into Multiple Classes?

**Simplicity**: YAGNI principle - no need for complexity  
**Small Surface Area**: Only 6 fields, no relationships  
**No Polymorphism**: No variants of GameState needed  
**Performance**: Single object, minimal overhead

### Why No Validation in Setters?

**Trust Boundary**: Validation happens in `game_logic.py` before state update  
**Simple Design**: State object is just a data holder  
**Performance**: No unnecessary checks on every field update

---

## Summary

The GameState entity provides a clean, simple data model for the Math Game:
- **Single source of truth** for all game state
- **Clear state transitions** with defined rules
- **No external dependencies** (pure Python dataclass-style)
- **Easy to test** and reason about
- **Appropriate scope** for the application requirements

This model directly maps to all 17 functional requirements in the specification while maintaining simplicity and clarity.
