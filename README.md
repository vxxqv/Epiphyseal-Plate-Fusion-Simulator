# Epiphyseal-Plate-Fusion-Simulator

[![Repository checks](https://github.com/vxxqv/Epiphyseal-Plate-Fusion-Simulator/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vxxqv/Epiphyseal-Plate-Fusion-Simulator/actions/workflows/ci.yml)

[Verification and examples](docs/verification.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

[Project overview](https://vxxqv.github.io/#epiphyseal-plate-fusion-simulator)

This hybrid C++/Python tool simulates epiphyseal plate fusion by modeling how factors like Estrogen, Thyroid, FGFR3, and Somatostatin affect epiphyseal plate fusion. The C++ engine handles the mathematical kinetic simulation, while an integrated Python script automatically exports a CSV data matrix and renders a final comparative graph.

## Install and run

Use a C++14 compiler and a Python interpreter available as `python` or `python3` on your path. From the repository root, install the plotting dependencies and build the simulator.

```bash
python -m pip install pandas matplotlib
g++ -std=c++14 Simulation.cpp -o simulation_run
```

Run `./simulation_run` on macOS or Linux, or `.\simulation_run.exe` in PowerShell. See [the build and run notes](Compile-and-Run) for a short reference.

## Example output

The simulator writes `epiphyseal_data.csv`, then uses the generated Python plotting script to save `Epiphyseal_Fusion_Graph.png`. The curves compare scenarios under the assumptions of this educational model.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
