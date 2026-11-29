# Verify the project and inspect an example

## Install and check

From the repository root, use Python 3.12. A fresh virtual environment keeps the check independent of other projects.

```bash
python -m venv .venv
# macOS or Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install pandas matplotlib
python -m unittest discover -s tests -v
```

The automated check builds the program in a temporary directory, verifies the full CSV against the reference at commit `771332b`, and checks the PNG signature. It also verifies that CSV-only runs skip plotting and that unavailable output paths cause a nonzero exit. The CSV uses LF line endings and a decimal point across operating systems.

## Example

Install a C++14 compiler before using the build and run commands in the README. The test uses `g++` unless the `CXX` environment variable selects another compiler.

Discuss the model and its software outputs in project issues. The example is educational and does not predict an individual outcome.

For the full workflow and project context, see the [README](../README.md).
