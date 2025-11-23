# Neural Network from Scratch

This project contains a series of Python scripts that build a neural network from the ground up, starting with basic neuron mathematics and progressively adding complexity. Each file represents a step in the learning process.

## Project Structure

The files are numbered to show the progression of the concepts:

*   **BasicMath-1.py**: Neuron Math - The fundamental calculation for a single neuron.
*   **Layering-2.py**: Layer Math - Expanding from a single neuron to a full layer.
*   **DynamicApproach-3.py**: Dynamic Layer - Using NumPy for more efficient layer calculations.
*   **Batching-4.py**: Batch Processing - Handling batches of inputs for training.
*   **ClassLayer-5.py**: Layer Class - Encapsulating layer logic into a Python class.
*   **ReLU-6.py**: ReLU Activation - Implementing the ReLU activation function.
*   **Softmax-6.py**: Softmax Function - Implementing the Softmax activation function.
*   **ActivationFunction-6.py**: Activation Function - A more general approach to activation functions on batches.
*   **NeuralNetwork-7.py**: Network Model - Combining layers and activations into a simple network.
*   **Softmax-8.py**: Softmax Implementation - A detailed, step-by-step implementation of Softmax.
*   **EntropyLoss-9.py**: Entropy Loss - Introduction to categorical cross-entropy loss.
*   **SoftmaxLoss-9.py**: Softmax Loss - Calculating loss from Softmax output.
*   **LossCalculation-10.py**: Loss Calculation - The complete forward pass of a model with loss calculation.

## Dependencies

This project uses the following libraries:
*   `numpy`
*   `nnfs`

Install them via pip:
```bash
pip install numpy nnfs
```

## Usage

Each file is a standalone script. You can run any of them to see the output and understand the concept it demonstrates.

```bash
python <filename>.py
```