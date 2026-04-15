import numpy as np

def generate_chaotic_key(initial, r, length):
    """
    Generates a binary random key sequence using the logistic map.
    initial (x0): Cryptographic key
    r: Chaotic regime parameter of the system (e.g., 3.99)
    """
    x = initial
    binary_seq = []
    
    # Iteration and thresholding process
    for _ in range(length):
        x = r * x * (1 - x)
        
        # Transition from continuous value to discrete value using 0.5 threshold
        if x > 0.5:
            binary_seq.append(1)
        else:
            binary_seq.append(0)
            
    return binary_seq

# Simulation Test
x0 = 0.12345  # Secret initial key
r_param = 3.99  # Chaotic region
key_length = 64 # 64-bit sequence

# Generation and printing to screen
encryption_key = generate_chaotic_key(x0, r_param, key_length)
print("Generated 64-bit Chaotic Key Sequence:")
print("".join(map(str, encryption_key)))