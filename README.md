# Quantum Random Number Generator (QRNG)

A quantum random number generator built from scratch using linear algebra and quantum mechanics principles.The Modern day search computer for the randomness might be solved by quantum computers, In cybersecurity if a the computer seed is stolen it will lead to vulernablites to the algorithm of the computer that is one of the reasons to search for the randomness.This is critical for cybersecurity - Encryption, key generation, and security protocols rely on randomness 

If you know nothing and learn the some of the terms used in this project you can check out exp.md
## Example Output

![QRNG Distribution](qrng_distribution.png)

*Histogram showing uniform distribution of quantum-generated random numbers*

## What is this?

This project simulates quantum superposition and measurement to generate random numbers. It demonstrates fundamental quantum computing concepts using only numpy - no quantum computing libraries required!

## Features

- **Pure implementation**: Built from scratch using linear algebra
- **Quantum simulation**: Implements qubits, Hadamard gates, and measurement
- **Visualization**: Histogram plots to verify randomness distribution
- **Educational**: Learn quantum mechanics through code

## How it works

1. **Initialize qubit** in |0⟩ state (represented as vector [1, 0])
2. **Apply Hadamard gate** to create equal superposition [0.707, 0.707]
3. **Measure the qubit** - collapses to 0 or 1 based on probability
4. **Repeat** for multiple bits to generate larger numbers
5. **Convert** binary bits to decimal numbers

## Mathematical Foundation

The Hadamard gate matrix:
```
H = 1/√2 × [[1,  1],
            [1, -1]]
```

When applied to |0⟩, creates superposition with 50/50 probability of measuring 0 or 1.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
Enter the bits: 2
Enter the sample size: 300
```

## Requirements

- Python 3.x
- numpy
- matplotlib

## Note on Randomness

This is a **simulation** of quantum mechanics using classical pseudo-random number generation. While it correctly implements quantum mechanical principles and would behave identically on real quantum hardware, the randomness comes from Python's pseudo-random generator, not true quantum randomness.

To achieve true quantum randomness, you would need:
- Access to real quantum hardware (IBM Quantum, Google, etc.)
- A hardware quantum random number generator
- Quantum computing cloud services with real quantum processors

## Learning Resources

This project demonstrates:
- Quantum state vectors and superposition
- Quantum gates as matrix operations
- Measurement and probability in quantum mechanics
- Binary to decimal conversion
- Statistical testing of randomness

## License

MIT License - see LICENSE file for details
