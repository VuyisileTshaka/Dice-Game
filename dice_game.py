import random
import time

def roll_dice(num_dice=1, sides=6):
    """Roll dice and return list of results + total"""
    results = [random.randint(1, sides) for _ in range(num_dice)]
    return results, sum(results)

def display_roll(results):
    """Show dice results with simple ASCII faces"""
    dice_faces = {
        1: ["┌─────┐", "│ │", "│ ● │", "│ │", "└─────┘"],
        2: ["┌─────┐", "│ ● │", "│ │", "│ ● │", "└─────┘"],
        3: ["┌─────┐", "│ ● │", "│ ● │", "│ ● │", "└─────┘"],
        4: ["┌─────┐", "│ ● ● │", "│ │", "│ ● ● │", "└─────┘"],
        5: ["┌─────┐", "│ ● ● │", "│ ● │", "│ ● ● │", "└─────┘"],
        6: ["┌─────┐", "│ ● ● │", "│ ● ● │", "│ ● ● │", "└─────┘"]
    }

    for i in range(5):
        line = " ".join(dice_faces[r][i] for r in results)
        print(line)

    print(f"\nRolled: {results} | Total: {sum(results)}")

def main():
    print("=== DICE ROLLER ===")
    print("Commands: roll, roll 2, roll 2d20, quit\n")

    while True:
        command = input("Your move > ").strip().lower()

        if command in ['q', 'quit', 'exit']:
            print("Thanks for playing!")
            break

        elif command == 'roll' or command == '':
            print("\nRolling...")
            time.sleep(0.3)
            results, total = roll_dice()
            display_roll(results)

        elif command.startswith('roll '):
            try:
                parts = command.split()
                if len(parts) == 2:
                    if 'd' in parts[1]:
                        num, sides = parts[1].split('d')
                        num_dice = int(num) if num else 1
                        sides = int(sides)
                    else:
                        num_dice = int(parts[1])
                        sides = 6

                    if num_dice < 1 or num_dice > 10:
                        print("Roll 1-10 dice at a time")
                        continue
                    if sides < 2 or sides > 100:
                        print("Use 2-100 sides per die")
                        continue

                    print(f"\nRolling {num_dice}d{sides}...")
                    time.sleep(0.3)
                    results, total = roll_dice(num_dice, sides)

                    if sides == 6:
                        display_roll(results)
                    else:
                        print(f"Rolled: {results} | Total: {total}")
                else:
                    print("Usage: roll, roll 3, or roll 2d20")
            except ValueError:
                print("Invalid format. Try: roll 2d20")
        else:
            print("Unknown command. Try: roll, roll 3, roll 2d20, quit")

if __name__ == "__main__":
    main()