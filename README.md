# Exact diagonal measurement protocols

A small Python reference implementation for evaluating finite adaptive quantum measurement protocols. Supply a sparse pure state and a tree of single-qubit measurements. The evaluator enumerates positive-probability leaves, returns their probabilities and relative output kets, and computes the expected number of measurements. All arithmetic uses Python fractions.

## Quick start

From this directory with Python 3.12, run:

```sh
python protocol.py example.json
python -m unittest -v
```

The example starts with a Bell pair. The first outcome triggers a measurement on the second qubit. The other outcome stops immediately. The three paths have probabilities 9/50, 8/25 and 1/2, giving a mean of 3/2 measurements.

## Input and output

Use integer or quoted rational amplitudes with a common implicit normalization. Qubit 0 is the leftmost bit. Each outcome has one real diagonal Kraus operator and a continuation node. Use null to stop. At each node the squared entries of all outcomes must sum to one separately for each basis value. Negative entries preserve relative signs. The implementation supports finite explicit trees, pure states and rational real coefficients.

In Python, call `evaluate(amplitudes, tree)` from the protocol module. Output kets retain their branch scale relative to the supplied input. Divide a returned ket by its own Euclidean norm for the conditional unit state. The command line serializes fractions as strings. Cost grows with the product of the number of visited nodes and input basis entries. Tree depth is subject to Python's recursion limit.
