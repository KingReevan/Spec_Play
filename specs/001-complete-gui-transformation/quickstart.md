# Quickstart Guide: Math Game GUI

**Feature**: GUI Transformation for Math Game  
**Last Updated**: 2026-01-17

## Overview

This guide helps you quickly get started with the Math Game GUI application - a graphical version of the console-based math quiz game. Answer math questions before the timer runs out to increase your score!

---

## Prerequisites

### System Requirements
- **Operating System**: Windows, macOS, or Linux
- **Python Version**: Python 3.x (any version with tkinter)
- **Dependencies**: None (tkinter is included with Python)

### Verify Python Installation

```bash
# Check Python version
python --version
# or
python3 --version

# Should output: Python 3.x.x
```

### Verify Tkinter Installation

```bash
# Test if tkinter is available
python -c "import tkinter; print('Tkinter is installed!')"
# or
python3 -c "import tkinter; print('Tkinter is installed!')"

# Should output: Tkinter is installed!
```

**Note**: Tkinter comes pre-installed with most Python distributions. If it's missing, install it:
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **Fedora**: `sudo dnf install python3-tkinter`
- **macOS**: Included with Python from python.org
- **Windows**: Included with Python installer

---

## Running the Application

### Launch GUI Version

```bash
# Navigate to project directory
cd /path/to/Spec_Play

# Run the GUI game
python main_gui.py
# or
python3 main_gui.py
```

A window will open displaying the game interface.

### Launch Console Version (Original)

```bash
# Run the original console game
python main.py
# or
python3 main.py
```

---

## How to Play

### Game Interface

```
┌─────────────────────────────────────────────────────┐
│ Timer: 5                              Score: 0      │
│                                                      │
│                                                      │
│                     5 + 3 = ?                        │
│                                                      │
│                                                      │
├─────────────────────────────────────────────────────┤
│  Your Answer: [________________]                     │
│  [Press Enter to submit]                             │
└─────────────────────────────────────────────────────┘
```

**Layout**:
- **Top Left**: Countdown timer (5 seconds per question)
- **Top Right**: Current score
- **Center**: Math question
- **Bottom**: Input field for your answer

### Gameplay Steps

1. **Game Starts Automatically**
   - First question appears immediately
   - Timer starts counting down from 5 seconds

2. **Answer the Question**
   - Type your numeric answer in the input field
   - Press **Enter** to submit

3. **Correct Answer**
   - Score increases by 1 point
   - Timer resets to 5 seconds
   - New question appears instantly

4. **Wrong Answer / Invalid Input / Time Expires**
   - Game ends immediately
   - Final score is displayed
   - "Restart Game" button appears

5. **Play Again**
   - Click "Restart Game" button
   - Returns to initial state with new questions

### Game Rules

- ✅ **Correct answer**: +1 point, continue playing
- ❌ **Wrong answer**: Game Over
- ❌ **Invalid input** (letters, symbols, empty): Game Over
- ⏰ **Timer reaches 0**: Game Over

**Goal**: Answer as many questions correctly as possible before making a mistake or running out of time!

---

## Question Types

The game generates random arithmetic questions:

| Operation | Example | Answer Range |
|-----------|---------|--------------|
| Addition | 5 + 3 = ? | 2 to 20 |
| Subtraction | 8 - 2 = ? | -9 to 9 |
| Multiplication | 4 * 7 = ? | 1 to 100 |

**Numbers Used**: Always between 1 and 10 (inclusive)

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| **Enter** | Submit answer |
| **Alt+F4** (Windows/Linux) or **Cmd+Q** (Mac) | Close application |

---

## Troubleshooting

### Issue: "tkinter module not found"

**Solution**: Install tkinter for your Python version
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora/Red Hat
sudo dnf install python3-tkinter

# macOS (if Python from Homebrew)
brew install python-tk
```

### Issue: Window appears too small or text is cut off

**Solution**: Resize the window manually. The minimum supported size is 400x300 pixels.

### Issue: Game doesn't respond to Enter key

**Solution**: 
1. Click inside the input field to ensure it has focus
2. Try clicking the input field then pressing Enter
3. If issue persists, check that tkinter is fully installed

### Issue: Timer doesn't count down

**Solution**: This indicates the `after()` method isn't working. Check your Python and tkinter installation.

### Issue: Application crashes on startup

**Solution**:
1. Verify Python 3.x is installed: `python --version`
2. Verify tkinter works: `python -c "import tkinter"`
3. Check console for error messages
4. Ensure `main_gui.py` and `gui/` directory exist

---

## Performance Notes

- **Launch Time**: Application should start in under 1 second
- **Response Time**: Answer submission should feel instant (<200ms)
- **Window Resizing**: Layout adapts smoothly to window size changes
- **Memory Usage**: Minimal (~10-20 MB typical)
- **CPU Usage**: Nearly zero when idle, brief spike during timer updates

---

## Accessibility Features

- **High Contrast**: Pure black text on white background (21:1 ratio)
- **Large Text**: Question displayed in 32pt font
- **Clear Layout**: Minimalistic design with no clutter
- **Keyboard Control**: Full gameplay via keyboard (no mouse required)

---

## Game Statistics

Track your performance manually:
- **Personal Best**: Highest score achieved
- **Average Score**: Track across multiple sessions
- **Accuracy Rate**: Correct answers / Total attempts

**Note**: The application does not persist scores. Use pen and paper or a separate file to track stats across sessions.

---

## Tips for High Scores

1. **Mental Math Practice**: Get comfortable with quick arithmetic
2. **Focus**: Avoid distractions, the timer moves fast!
3. **Type Accurately**: Invalid input (typos) ends the game
4. **Stay Calm**: Pressure can lead to mistakes
5. **Pattern Recognition**: Multiplication facts (2x2, 5x3, etc.) appear often

---

## File Structure

```
Spec_Play/
├── main.py              # Original console game
├── main_gui.py          # GUI entry point ← Run this for GUI
├── game_logic.py        # Shared game logic
└── gui/
    ├── __init__.py
    ├── app.py           # Main application window
    ├── components.py    # UI components
    └── styles.py        # Colors and fonts
```

---

## FAQ

**Q: Can I customize the colors?**  
A: No, the design is intentionally minimalistic with fixed black and white colors.

**Q: Can I change the time limit?**  
A: Not in the GUI version. The 5-second limit is built into the game design. You can modify `TIME_LIMIT` in the code if needed.

**Q: Is there a leaderboard?**  
A: No, scores are not saved. You can manually record your high scores.

**Q: Can I pause the game?**  
A: No, there is no pause functionality. The game is designed for continuous play.

**Q: What's the highest possible score?**  
A: Unlimited! The game can handle 100+ consecutive correct answers without issues.

**Q: Does the game get harder?**  
A: No, difficulty remains constant. Questions are always random operations with numbers 1-10.

**Q: Can I play on a tablet or phone?**  
A: This is a desktop application. Mobile versions are not currently supported.

---

## Getting Help

If you encounter issues:

1. **Check Prerequisites**: Ensure Python 3.x and tkinter are installed
2. **Read Error Messages**: Check terminal/console for specific errors
3. **Verify Files**: Ensure all required files exist (see File Structure above)
4. **Test Console Version**: Run `python main.py` to verify Python works
5. **Reinstall Tkinter**: Use package manager commands from Troubleshooting section

---

## What's Next?

- **Compete with Friends**: Manually compare scores
- **Practice Mental Math**: Use the game as a training tool
- **Set Personal Goals**: Try to beat your high score
- **Explore Code**: Check out the source to learn Tkinter programming

---

## Version Information

- **Application**: Math Game GUI v1.0
- **Python Requirement**: 3.x (any version)
- **Tkinter Version**: Bundled with Python (version varies)
- **License**: See project LICENSE file

---

## Quick Reference Card

```
┌─────────────────────────────────────────────┐
│          MATH GAME - QUICK REFERENCE        │
├─────────────────────────────────────────────┤
│ Start:   python main_gui.py                 │
│ Answer:  Type number + Press Enter          │
│ Timer:   5 seconds per question             │
│ Scoring: +1 per correct answer              │
│ Lose:    Wrong answer / Invalid / Timeout   │
│ Restart: Click "Restart Game" button        │
│ Exit:    Alt+F4 (Win) / Cmd+Q (Mac)         │
└─────────────────────────────────────────────┘
```

---

**Ready to Play?** Run `python main_gui.py` and test your math skills! 🎯
