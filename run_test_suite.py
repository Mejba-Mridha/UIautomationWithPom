import pytest
import glob
from pathlib import Path
from config.environment.base_config import BaseConfig

# Define test files or directories to run
TEST_FILES = [
    "tests/test_login.py",
    "tests/test_inventory.py",
]

# Define Allure reporting arguments
ALLURE_ARGS = [
    f"--alluredir={BaseConfig.REPORT_DIR}/allure_results",
    "--clean-alluredir"  # Clean Allure results directory before running
]


def get_test_files(test_paths):
    """Resolve test files from paths or directories."""
    resolved_files = []
    for path in test_paths:
        path = Path(path)
        if path.is_file() and path.suffix == '.py':
            resolved_files.append(str(path))
        elif path.is_dir():
            py_files = glob.glob(str(path / "**/*.py"), recursive=True)
            resolved_files.extend(py_files)
        else:
            print(f"Warning: {path} is not a valid file or directory, skipping.")
    if not resolved_files:
        raise ValueError("No valid test files found in provided paths.")
    return resolved_files


def main():
    """Run pytest with specified test files and Allure reporting."""
    try:
        test_files = get_test_files(TEST_FILES)
        print(f"Running tests: {test_files}")

        pytest_args = [
            "--test-browser=chrome",
            "--headless=False",
            "-v",
            "--tb=short",
        ] + test_files + ALLURE_ARGS

        print(f"Executing pytest with args: {pytest_args}")
        exit_code = pytest.main(pytest_args)

        if exit_code == 0:
            print("All tests passed successfully!")
        else:
            print(f"Tests failed with exit code: {exit_code}")

        return exit_code
    except Exception as e:
        print(f"Error running tests: {e}")
        return 1


if __name__ == "__main__":
    exit_code = main()
    exit(exit_code)
