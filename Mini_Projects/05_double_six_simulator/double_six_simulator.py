# Mini Project - Double Six Dice Simulator

import random

TARGET_COUNT = 10

double_six_count = 0
total_attempts = 0

print("=== DOUBLE SIX DICE SIMULATOR ===")

# Continue until the target is reached.

while double_six_count < TARGET_COUNT:

    total_attempts += 1

    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    if dice1 == 6 and dice2 == 6:

        double_six_count += 1

        print(
            f"Double six #{double_six_count} "
            f"found on attempt {total_attempts}."
        )

# Calculate the experimental probability.

probability = double_six_count / total_attempts

print("-" * 40)
print(f"Total attempts: {total_attempts}")
print(f"Double six outcomes: {double_six_count}")
print(f"Experimental probability: {probability:.2%}")
print(f"Theoretical probability: {1 / 36:.2%}")
print("Simulation completed.")
