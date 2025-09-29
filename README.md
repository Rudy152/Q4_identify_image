# Q4_identify_image - Reaction Time Experiment

This is a psychology experiment program for measuring reaction time to dog images.

## Experiment Flow

1. **Fixation Phase**: Display gray background with white fixation cross for 3 seconds
2. **Stimulus Phase**: Display dog image (randomly fetched from the internet)
3. **Response Phase**: Detect spacebar press and record time interval from image display to key press
4. **Results Phase**: Display reaction time results

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Experiment

```bash
python reaction_time_experiment.py
```

## Controls

- **SPACEBAR**: Press when you see the dog image to record reaction time
- **ESC key**: Exit experiment at any time
- **Any key**: Start the experiment
- **SPACEBAR** (results page): Restart the experiment

## Technical Features

- Fullscreen display ensures immersive experience
- Random dog images fetched from the internet for variety in each experiment
- Precise time measurement (millisecond accuracy)
- Support for repeated experiments
- Clean user interface

## System Requirements

- Python 3.6+
- Internet connection (for downloading dog images)
- Operating system that supports pygame (Windows, macOS, Linux)

## Notes

- Ensure quiet experimental environment to reduce distractions
- Recommended to conduct multiple tests under same conditions for reliable data
- If network connection fails, the program will use a backup placeholder image
