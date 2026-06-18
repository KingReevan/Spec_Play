"""Shared game logic for Math Game (console and GUI versions).

This module provides core game functionality used by both GUI (main_gui.py)
and console (main.py) versions of the Math Game. It ensures 100% functional
equivalence across implementations as specified in FR-015 and SC-006.

Functions:
    generate_question: Create a random arithmetic problem
    validate_answer: Check user input against correct answer
"""

import random


def generate_question():
    """Generate a random math question and its answer.
    
    Creates an arithmetic problem using:
    - Two random operands between 1 and 10 (inclusive)
    - One random operator from addition (+), subtraction (-), or multiplication (*)
    
    Returns:
        tuple: A 2-element tuple containing:
            - str: The question text (e.g., "5 + 3")
            - int: The correct answer
    
    Examples:
        >>> question, answer = generate_question()
        >>> question
        '7 * 8'
        >>> answer
        56
        
    Note:
        This function preserves the original console game logic (FR-015).
        All operands are positive integers 1-10, matching main.py behavior.
    """
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    op = random.choice(["+", "-", "*"])

    if op == "+":
        return f"{a} + {b}", a + b
    elif op == "-":
        return f"{a} - {b}", a - b
    else:
        return f"{a} * {b}", a * b


def validate_answer(user_input, correct_answer):
    """Validate user input against the correct answer.
    
    Checks if the user's input is:
    1. Non-empty and non-whitespace
    2. A valid integer (can be converted from string)
    3. Equal to the correct answer
    
    Args:
        user_input (str): The raw input string from the user
        correct_answer (int): The expected correct answer
    
    Returns:
        tuple: A 2-element tuple containing:
            - bool: True if input is valid format and correct, False otherwise
            - str: Status code - one of:
                * "correct": Valid input matching correct answer
                * "incorrect": Valid input not matching correct answer
                * "invalid": Input is empty, whitespace, or non-numeric
    
    Examples:
        >>> validate_answer("8", 8)
        (True, 'correct')
        >>> validate_answer("5", 8)
        (False, 'incorrect')
        >>> validate_answer("", 8)
        (False, 'invalid')
        >>> validate_answer("abc", 8)
        (False, 'invalid')
        
    Note:
        This function supports Game Over conditions (FR-008, FR-009):
        - "incorrect" triggers Game Over
        - "invalid" (non-numeric/empty) triggers Game Over
    """
    # Check for empty or whitespace-only input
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
