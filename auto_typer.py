import pyautogui
import time

print("AUTO-TYPER BOT")
print("Type like a hacker. Works anywhere.\n")

# === CONFIG ===
message = input("Message to type: ")
delay_between_chars = float(input("Delay between chars (0 for instant, 0.1 for human): "))
start_delay = float(input("Start delay (seconds): "))

print(f"\nGet ready! Bot starts in {start_delay} seconds...")
time.sleep(start_delay)

print("TYPING NOW...")

for char in message:
    pyautogui.typewrite(char)
    time.sleep(delay_between_chars)

print("\nDONE! Message sent.")
input("Press Enter to exit...")