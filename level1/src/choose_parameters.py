"""Compatibility entry point for the earlier interactive parameter script.

Parameter groups are now set in config/model_parameters.json, and the
complete analysis is run with src/run_level1.py.
"""


def choose_parameters():
    """Explain where to set parameter groups without prompting for input."""
    print("Edit level1/config/model_parameters.json to choose parameter groups.")
    print("Then run: python3 level1/src/run_level1.py")


if __name__ == "__main__":
    choose_parameters()
