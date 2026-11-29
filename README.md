# Epiphyseal-Plate-Fusion-Simulator

[![Repository checks](https://github.com/vxxqv/Epiphyseal-Plate-Fusion-Simulator/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vxxqv/Epiphyseal-Plate-Fusion-Simulator/actions/workflows/ci.yml)

[Verification and examples](docs/verification.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

[Project overview](https://vxxqv.github.io/#epiphyseal-plate-fusion-simulator)

This hybrid C++/Python tool simulates epiphyseal plate fusion by modeling how factors like Estrogen, Thyroid, FGFR3, and Somatostatin affect epiphyseal plate fusion. The C++ engine handles the mathematical kinetic simulation, while an integrated Python script automatically exports a CSV data matrix and renders a final comparative graph.

## Install and run

Use a C++14 compiler. From the repository root, build the simulator with `g++`.

```bash
g++ -std=c++14 Simulation.cpp -o simulation_run
```

On Windows, use `-o simulation_run.exe` for the output and run it as `.\simulation_run.exe` in PowerShell.

To produce the CSV with just the compiled simulator, run `./simulation_run --csv-only`. To also produce a PNG, install the plotting dependencies into the Python environment on your path and run the simulator without arguments.

```bash
python -m pip install pandas matplotlib
./simulation_run
```

Use `python3` in the install command if that is your Python command. See [the build and run notes](Compile-and-Run) for additional examples.

## Example output

The simulator writes `epiphyseal_data.csv` in the working directory. In the default mode it then generates `plot_fusion.py` to save `Epiphyseal_Fusion_Graph.png` without opening a graphical window. The curves compare scenarios under the assumptions of this educational model.

The program exits with status `1` if a requested output fails and `2` for invalid command-line arguments. A completed CSV remains available after a plotting failure.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
