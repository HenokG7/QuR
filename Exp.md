# Quantum Random Number Generator - Learning Notes

<details>
<summary>1. What's a qubit?</summary>

- It is a bit but in quantum computers it doesn't simply show 0 or 1, it is in both states simultaneously until it is measured then it collapses to 0 or 1

</details>

<details>
<summary>2. What is superposition?</summary>

- It is the state in which qubits are in both 0 and 1

</details>

<details>
<summary>3. How do we represent qubits mathematically?</summary>

- We represent them in a 2D matrix

</details>

<details>
<summary>4. What does this mean |0⟩?</summary>

- It is just a notation for representing bits in this case as a vector |0⟩=[1,0]
- 1 tells us that it is 100 percent in 0 state and 0 tells us it is 0 percent in state 1

</details>

<details>
<summary>5. What is a Gate?</summary>

- An operation that changes the qubit's state

</details>

<details>
<summary>6. What is the Hadamard Gate?</summary>

- It is an important gate for randomness. It takes |0⟩ and puts it into perfect superposition

</details>

<details>
<summary>7. Why is the Hadamard Gate a 2x2 matrix?</summary>

- It depends on the matrix we are going to apply it to because of the matrix multiplication rule

</details>

<details>
<summary>8. What does measurement do to a qubit?</summary>

- When you try to measure a qubit in superposition it collapses to 0 or 1

</details>

<details>
<summary>9. What does randomness mean and did we achieve it in this project?</summary>

- Randomness mathematically shouldn't show patterns that could be predicted. No, we didn't achieve it in this project as this is only a simulation and relies on the numpy.choice() function to choose - it is pseudo-random number generation

</details>