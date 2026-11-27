# Mini Project - Dice Probability Simulator

import random

dice_counts = {number: 0 for number in range(1, 7)}

total_rolls = 100

# Simulate rolling a die.

for i in range(total_rolls):
    dice = random.randint(1, 6)
    dice_counts[dice] += 1

# Display the simulation results.

print("=== DICE PROBABILITY SIMULATOR ===")
print(f"Total rolls: {total_rolls}")
print("-" * 40)

for dice, count in dice_counts.items():

    probability = count / total_rolls

    print(f"Dice value: {dice}")
    print(f"Frequency: {count}")
    print(f"Experimental probability: {probability:.2%}")
    print("-" * 40)

print(f"Theoretical probability: {1 / 6:.2%}")
