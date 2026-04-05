# Sound Therapy 🧘

A Python terminal app that plays brainwave frequency audio to enhance mental states — from deep sleep to peak cognitive performance.

---

### What are Brainwave Frequencies?

The human brain produces electrical activity at different frequencies depending on your mental state. Sound therapy uses audio tuned to these frequencies to guide your brain into a desired state.

| # | State | Wave | Frequency | Effect |
|---|-------|------|-----------|--------|
| 1 | Deep Sleep | Delta | 0.5 - 4 Hz | Deep dreamless sleep and healing |
| 2 | Meditation | Theta | 4 - 8 Hz | Deep relaxation and creativity |
| 3 | Relaxation | Alpha | 8 - 14 Hz | Calm, stress relief |
| 4 | Focus | Beta | 14 - 30 Hz | Active thinking and concentration |
| 5 | High-level Cognition | Gamma | 30 - 100 Hz | Peak mental performance |

---

### Features

- 🎵 Plays brainwave frequency audio instantly
- 🧠 5 scientifically mapped mental states
- 📊 Shows frequency range and effect before playing
- ⌨️ Ctrl+C to stop playback anytime
- 🛡️ Input validation — won't crash on wrong input

---

### Demo

```
=============================================
            THE SOUND THERAPY
=============================================
  1. Deep Sleep      (Delta Waves | 0.5 - 4 Hz)
  2. Meditation      (Theta Waves | 4 - 8 Hz)
  3. Relaxation      (Alpha Waves | 8 - 14 Hz)
  4. Focus           (Beta Waves  | 14 - 30 Hz)
  5. High-level Cognition (Gamma Waves | 30 - 100 Hz)
  6. Exit
=============================================

▶ Playing: Focus
   Wave    : Beta Waves
   Range   : 14 - 30 Hz
   Effect  : Active thinking, concentration, and problem solving.
```

---

### Installation

```bash
# Clone the repository
git clone https://github.com/ParthJindal1000/sound-therapy

# Install dependencies
pip install playsound

# Run the app
python sound_therapy.py
```

---

### Project Structure

```
sound-therapy/
│
├── sound_therapy.py    # Main application
├── README.md           # Documentation
└── Audio/              # Brainwave audio files
    ├── Delta.mp3
    ├── Theta.mp3
    ├── Alpha.mp3
    ├── Beta.mp3
    └── Gamma.mp3
```

---

> **Note:** Audio files not included due to size. 
> Download brainwave frequencies from any free source 
> and place them in the Audio/ folder as:
> Delta.mp3, Theta.mp3, Alpha.mp3, Beta.mp3, Gamma.mp3

*Built with Python | By [Parth Jindal](https://github.com/ParthJindal1000)*
