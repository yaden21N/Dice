import sys
import random


def parse(argv=None):
 
    if argv is None:
        argv = sys.argv[1:]  # skipping the script name

    arguements = {}
    i = 0
    while i < len(argv):
        if argv[i].startswith("--") and i + 1 < len(argv):
            arguements[argv[i]] = argv[i + 1]
            i += 2
        else:
            print(f"Unexpected argument near {argv[i]}")
            sys.exit(1)

    # Required values
    try:
        dice = int(arguements["--dice"])
        faces = int(arguements["--faces"])
        rolls = int(arguements["--rolls"])
        weights_raw = arguements["--weights"]
    except KeyError as missing:
        print(f"Missing required flag: {missing}")
        sys.exit(1)


    bins = int(arguements.get("--bins", 10))

    weights = [int(w.strip()) for w in weights_raw.split(",") if w.strip()]
    if len(weights) != faces:
        print("Error: number of weights must match faces.")
        sys.exit(1)

    return {
        "dice": dice,
        "faces": faces,
        "rolls": rolls,
        "weights": weights,
        "bins": bins,
    }


def roll_one_die(faces, weights):
    """Roll one weighted die and return the face value."""
   
    total_weight = 0
    for weight in weights:
        total_weight = total_weight + weight
    
    # Pick a random number between 0 and total_weight
    random_num = random.uniform(0, total_weight)
    
  
    current_sum = 0
    for i in range(faces):
        current_sum = current_sum + weights[i]
        if random_num <= current_sum:
            return i + 1  # Face values are 1, 2, 3, etc.
    



def roll_dice(num_dice, faces, weights):
    """Roll multiple dice and return the sum."""
    total = 0
    for i in range(num_dice):
        face_value = roll_one_die(faces, weights)
        total = total + face_value
    return total


def simulate_rolls(num_dice, faces, weights, num_rolls):
    """Simulate many rolls and return a list of all the sums."""
    results = []
    for i in range(num_rolls):
        sum_value = roll_dice(num_dice, faces, weights)
        results.append(sum_value)
    return results


def count_frequencies(results):
    """Count how many times each outcome appears."""
    frequency = {}
    for outcome in results:
        if outcome in frequency:
            frequency[outcome] = frequency[outcome] + 1
        else:
            frequency[outcome] = 1
    return frequency


def print_frequency_table(frequency):

    print("\nFrequency Distribution:\n")
    print("Outcome  Frequency")
    
    
    outcomes = list(frequency.keys())
    outcomes.sort()
    
    # Print each outcome and its frequency
    for outcome in outcomes:
        print(f"{outcome:<8} {frequency[outcome]}")


def print_histogram(frequency):
  
    print("\nHistogram:\n")

    outcomes = list(frequency.keys())
    outcomes.sort()
    

    max_freq = 0
    for outcome in outcomes:
        if frequency[outcome] > max_freq:
            max_freq = frequency[outcome]
    
    
    if max_freq > 0:
        scale = 50.0 / max_freq
    else:
        scale = 1
    
    # Print each outcome with its bar
    for outcome in outcomes:
        freq = frequency[outcome]
        num_asterisks = int(freq * scale)
        bar = "*" * num_asterisks
        print(f"{outcome}:  {bar}")


def calculate_mean(results):
    """Calculate the mean (average) of the results."""
    total = 0
    for value in results:
        total = total + value
    mean = total / len(results)
    return mean


def calculate_median(results):
    """Calculate the median (middle value) of the results."""
    sorted_results = sorted(results)
    n = len(sorted_results)
    
    if n % 2 == 0:
        mid1 = sorted_results[n // 2 - 1]
        mid2 = sorted_results[n // 2]
        median = (mid1 + mid2) / 2.0
    else:
        # Odd number of values
        median = sorted_results[n // 2]
    
    return median


def calculate_mode(frequency):
    """Calculate the mode (most common value) of the results."""
    max_freq = 0
    mode_value = 0
    
    for outcome in frequency:
        if frequency[outcome] > max_freq:
            max_freq = frequency[outcome]
            mode_value = outcome
    
    return mode_value


def calculate_variance(results, mean):
    """Calculate the variance of the results."""
    total_squared_diff = 0
    for value in results:
        diff = value - mean
        squared_diff = diff * diff
        total_squared_diff = total_squared_diff + squared_diff
    
    variance = total_squared_diff / len(results)
    return variance


def calculate_std_dev(variance):
    """Calculate the standard deviation from variance."""
    import math
    std_dev = math.sqrt(variance)
    return std_dev


def print_statistics(results, frequency):
  
    print("\nSummary Statistics:\n")
    
    # Calculate mean
    mean = calculate_mean(results)
    print(f"Mean: {mean:.1f}")
    
    # Calculate median
    median = calculate_median(results)
    print(f"Median: {median:.1f}")
    
    # Calculate mode
    mode = calculate_mode(frequency)
    print(f"Mode: {mode:.1f}")
    
    # Calculate variance
    variance = calculate_variance(results, mean)
    print(f"Variance: {variance:.1f}")
    
    # Calculate standard deviation
    std_dev = calculate_std_dev(variance)
    print(f"Standard Deviation: {std_dev:.1f}")


def print_config(config):
    print(f"Number of Dice: {config['dice']}")
    print(f"Number of Rolls: {config['rolls']}")
    print(f"Dice Faces: {config['faces']}")
    print(f"Weights: {config['weights']}")


if __name__ == "__main__":
    cfg = parse()
    print_config(cfg)
    
    # Simulate all the dice rolls
    results = simulate_rolls(cfg['dice'], cfg['faces'], cfg['weights'], cfg['rolls'])
    
    # Count how many times each outcome appears
    frequency = count_frequencies(results)
    
    # Print frequency distribution table
    print_frequency_table(frequency)
    
    # Print histogram
    print_histogram(frequency)
    
    # Calculate and print statistics
    print_statistics(results, frequency)