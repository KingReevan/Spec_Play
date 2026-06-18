import random
import threading
import queue
import time

TIME_LIMIT = 5# seconds per question

def timed_input(prompt, timeout):
    q = queue.Queue()

    def get_input():
        try:
            q.put(input(prompt))
        except EOFError:
            q.put(None)

    thread = threading.Thread(target=get_input)
    thread.daemon = True
    thread.start()

    try:
        return q.get(timeout=timeout)
    except queue.Empty:
        return None


def generate_question():
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    op = random.choice(["+", "-", "*"])

    if op == "+":
        return f"{a} + {b}", a + b
    elif op == "-":
        return f"{a} - {b}", a - b
    else:
        return f"{a} * {b}", a * b


def game():
    score = 0
    print("🎯 Math Game Started!")
    print(f"You have {TIME_LIMIT} seconds per question.\n")

    while True:
        question, answer = generate_question()
        start_time = time.time()

        user_input = timed_input(
            f"Question: {question} = ", TIME_LIMIT
        )

        if user_input is None:
            print("\n⏰ Time's up!")
            break

        try:
            if int(user_input) != answer:
                print("❌ Wrong answer!")
                break
        except ValueError:
            print("❌ Invalid input!")
            break

        score += 1
        print("✅ Correct!\n")

    print(f"\n💀 Game Over, Your Score: {score}")


if __name__ == "__main__":
    game()
