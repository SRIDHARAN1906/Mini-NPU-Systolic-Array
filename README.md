# Mini NPU · 4×4 systolic array

This project explores a Verilog accelerator for matrix multiplication. Each output element is a four-term dot product. The verification goal is to distinguish arithmetic errors from data arriving at the wrong processing element or clock cycle.

**Available now** — [Python matrix reference](verification/reference.py). The RTL, clock schedule and hardware measurements are pending.

## Generate test vectors

Run from the repository root with Python 3.8 or newer.

```sh
python verification/reference.py
```

The script prints 12 JSON lines. Each object contains a case name, two input matrices (`a` and `b`) and the expected matrix (`expected`). All matrices use row-major order. No external libraries are required.

| Case | Expected behavior |
| --- | --- |
| Identity | Preserve every element of the left matrix |
| Zero | Produce 16 zeros |
| Reverse columns | Map the first row from [0, 1, 2, 3] to [3, 2, 1, 0] |
| Row sums | Repeat each row sum across four columns |
| Eight seeded pairs | Exercise nonuniform operands with reproducible inputs |

The first four cases include independent checks of the reference calculation. The remaining eight use seed 1906.

## Comparing against RTL

Capture the 16 valid outputs and map them to their row and column positions before comparing them with the reference. For example, the first row in the row-sums case must produce [6, 6, 6, 6].

Python uses unbounded integer arithmetic here. Confirm the RTL input width, signedness, accumulator width and overflow policy before interpreting mismatches. The generator does not model clock cycles or measure throughput.
