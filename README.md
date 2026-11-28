# Epiphyseal-Plate-Fusion-Simulator

[Project overview](https://vxxqv.github.io/#epiphyseal-plate-fusion-simulator)

This hybrid C++/Python tool simulates epiphyseal plate fusion by modeling how factors like Estrogen, Thyroid, FGFR3, and Somatostatin affect epiphyseal plate fusion. The C++ engine handles the mathematical kinetic simulation, while an integrated Python script automatically exports a CSV data matrix and renders a final comparative graph.

## Quick start

Install the [Python plotting dependencies](prerequisites) and have Python available on your PATH. Compile with `g++ -std=c++14 Simulation.cpp -o simulation_run`. Run `./simulation_run` on macOS/Linux or `.\simulation_run.exe` in PowerShell.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
