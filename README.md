# Dice Simulator

A Python program that simulates rolling weighted dice and analyzes the results with statistics and visualizations.

## What It Does

This program simulates rolling multiple dice (with custom weights) many times and then:
- Shows how often each outcome appears (frequency distribution)
- Displays a visual histogram of the results
- Calculates statistical measures like mean, median, mode, variance, and standard deviation

## Features

- **Weighted Dice**: You can assign different probabilities to each face of the die
- **Multiple Dice**: Roll any number of dice at once
- **Statistical Analysis**: Automatically calculates mean, median, mode, variance, and standard deviation
- **Visual Output**: Shows both a frequency table and a histogram of results

## Usage

Run the program from the command line with the following required arguments:

```bash
python dice_simulator.py --dice <number> --faces <number> --rolls <number> --weights <comma-separated-weights>
```

### Arguments

- `--dice`: Number of dice to roll each time
- `--faces`: Number of faces on each die (e.g., 6 for a standard die)
- `--rolls`: Number of times to roll the dice
- `--weights`: Comma-separated list of weights for each face (must match the number of faces)
- `--bins`: (Optional) Number of bins for histogram (default: 10)

### Example

Simulate rolling 2 six-sided dice 1000 times with equal weights:

```bash
python dice_simulator.py --dice 2 --faces 6 --rolls 1000 --weights 1,1,1,1,1,1
```

Simulate rolling 1 weighted die where face 6 is twice as likely:

```bash
python dice_simulator.py --dice 1 --faces 6 --rolls 500 --weights 1,1,1,1,1,2
```

## Output

The program displays:
1. Configuration summary (number of dice, rolls, faces, weights)
2. Frequency distribution table
3. Histogram visualization
4. Summary statistics (mean, median, mode, variance, standard deviation)

## Requirements

- Python 3.x
- Standard library only (no external dependencies)
