
import subprocess
import sys
from langchain_core.tools import tool

@tool
def install_package(package_name: str) -> str:
    """Installs a Python package using pip.

Args:
    package_name: The name of the package to install.

Returns:
    A message indicating whether the installation was successful.
    """
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        return f"Package '{package_name}' installed successfully."
    except subprocess.CalledProcessError as e:
        return f"Failed to install package '{package_name}'. Error: {e}"
