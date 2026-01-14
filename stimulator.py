# simulator.py
import random

# A simple list of possible metrics for each decision
metrics = ["Sleep", "Productivity", "Mood", "Stress", "Energy", "Focus"]

# Function to generate a random effect for each metric
def generate_effect(metric, option_type):
    # Option_type can be "do" or "skip"
    if metric in ["Sleep", "Energy", "Mood", "Focus"]:
        if option_type == "do":
            return random.randint(-2, 2) * 5  # values in percentage
        else:
            return random.randint(0, 3) * 5
    elif metric in ["Productivity", "Stress"]:
        if option_type == "do":
            return random.randint(-3, 1) * 5
        else:
            return random.randint(0, 3) * 5
    else:
        return random.randint(-5, 5)

# Function to calculate a simple regret score
def calculate_regret(effects):
    regret = 0
    for metric, value in effects.items():
        if value < 0:
            regret += abs(value)
    # Normalize to a 0-100 scale
    if regret > 100:
        regret = 100
    return regret

# Function to simulate one decision option
def simulate_option(option_type):
    effects = {}
    for metric in metrics:
        effects[metric] = generate_effect(metric, option_type)
    regret = calculate_regret(effects)
    return effects, regret

# Function to print the results nicely
def print_results(option_name, effects, regret):
    print(f"\nOption: {option_name}")
    for metric, value in effects.items():
        sign = "+" if value >= 0 else ""
        print(f"- {metric}: {sign}{value}%")
    print(f"- Regret: {regret}%")

# Main function
def main():
    print("=== Decision Regret Simulator ===")
    decision = input("What are you deciding? ")

    print("\nSimulating outcomes...")
    # Option A: Do it
    effects_a, regret_a = simulate_option("do")
    print_results(f"Do '{decision}'", effects_a, regret_a)

    # Option B: Skip it
    effects_b, regret_b = simulate_option("skip")
    print_results(f"Skip '{decision}'", effects_b, regret_b)

    # Give a simple recommendation
    print("\n=== Recommendation ===")
    if regret_a < regret_b:
        print(f"You should go for it! Doing '{decision}' has less regret.")
    elif regret_b < regret_a:
        print(f"You might want to skip it. Skipping '{decision}' has less regret.")
    else:
        print(f"Either choice is fine. Regret is about the same!")

if __name__ == "__main__":
    main()
