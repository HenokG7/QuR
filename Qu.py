import numpy as np
import matplotlib.pyplot as plt
def init_qubit():
    # creates a qubit

    state = np.array([1,0],dtype=complex)
    return state 
def create_hadamardgate():
    #hadmard gate used to but qubits to perfect superposition
    H = 1/np.sqrt(2)* np.array([[1,1],[1,-1]],dtype=complex)
    return H

def apply_gate(gate,state):
    #applies the quatum gate to the qubit state
    new_state = gate @ state
    return new_state
def measure_qubit(state):
    #measure qubit causing it to collapse it 0 or 1
    prob0 = np.abs(state[0])**2
    prob1 = np.abs(state[1])**2
    finalMes= np.random.choice([0,1],p=[prob0,prob1])
    return finalMes
def generate_randomnum(num_bits):
    bits = []
    for i in range(num_bits):
        qubit=init_qubit()
        H=create_hadamardgate()
        superposition =apply_gate(H,qubit)
        result = measure_qubit(superposition)
        #numpay stores it as np.int64(0) string but I want it to be integer
        bits.append(int(result))
    binary_string= ''.join(map(str,bits))
    decimal_num = int(binary_string,2)
    # print(f"Bits:{bits}")
    # print(f"binary:{binary_string}")
    # print(f"decimal num:{decimal_num}")
    return decimal_num
# bits=int(input("input the bits: ")) 
# generate_randomnum(bits)
# qubit = init_qubit()
# H = create_hadamardgate()
# superposition = apply_gate(H,qubit)
# result = measure_qubit(superposition)
# print(f"random bit: {result}")
def visualize_randomness(num_bits,num_sample):
#visualize randmoness to check if its truly random it should be uniform
    numbers = [generate_randomnum(num_bits) for x in range(num_sample)]
    plt.hist(numbers,bins=range(2**num_bits+1),edgecolor='blue')
    
    plt.xlabel("Random Number")
    plt.ylabel("Frequency(How many times it appeard)")
    plt.title(f"Quantum random number generator distrubion: {num_sample} samples, {num_bits} bits")
    plt.show()
    pass
num_bits=int(input("Enter the bits: "))
num_sample=int(input("Enter the sample size: "))
visualize_randomness(num_bits,num_sample)