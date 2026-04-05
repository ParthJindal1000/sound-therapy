from playsound import playsound

therapies = {
    1: {
        "name": "Deep Sleep",
        "wave": "Delta Waves",
        "hz": "0.5 - 4 Hz",
        "description": "Slowest brainwave frequency, associated with deep dreamless sleep and healing.",
        "file": "Audio/Delta.mp3"
    },
    2: {
        "name": "Meditation",
        "wave": "Theta Waves",
        "hz": "4 - 8 Hz",
        "description": "Deep relaxation, creativity, and meditative states of consciousness.",
        "file": "Audio/Theta.mp3"
    },
    3: {
        "name": "Relaxation",
        "wave": "Alpha Waves",
        "hz": "8 - 14 Hz",
        "description": "Calm, relaxed alertness. Ideal for stress relief and light relaxation.",
        "file": "Audio/Alpha.mp3"
    },
    4: {
        "name": "Focus",
        "wave": "Beta Waves",
        "hz": "14 - 30 Hz",
        "description": "Active thinking, concentration, and problem solving.",
        "file": "Audio/Beta.mp3"
    },
    5: {
        "name": "High-level Cognition",
        "wave": "Gamma Waves",
        "hz": "30 - 100 Hz",
        "description": "Peak mental performance, memory recall, and advanced cognitive processing.",
        "file": "Audio/Gamma.mp3"
    },
}


def show_menu():
    print("\n" + "=" * 45)
    print("            THE SOUND THERAPY")
    print("=" * 45)
    for key, value in therapies.items():
        print(f"  {key}. {value['name']} ({value['wave']} | {value['hz']})")
    print("  6. Exit")
    print("=" * 45)


def main():
    print("\nWelcome to Sound Therapy")
    print("Harness the power of brainwave frequencies.")

    while True:
        show_menu()

        try:
            choice = int(input("\nType Here --> "))

            if choice == 6:
                print("\nStay relaxed. Goodbye! 🧘")
                break

            elif choice in therapies:
                therapy = therapies[choice]
                print(f"\n▶ Playing: {therapy['name']}")
                print(f"   Wave    : {therapy['wave']}")
                print(f"   Range   : {therapy['hz']}")
                print(f"   Effect  : {therapy['description']}")
                print("\nPress Ctrl+C to stop playing.\n")
                playsound(therapy['file'])

            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

        except ValueError:
            print("Please enter a number, not text.")

        except KeyboardInterrupt:
            print("\n\nPlayback stopped.")


if __name__ == "__main__":
    main()