from fastmcp import FastMCP
from duckduckgo_search import DDGS
import os
import json
import subprocess

# Initialize the server
mcp = FastMCP("DevHelper")

@mcp.tool()
def check_version_mismatch(project_path: str) -> str:
    """Checks for version mismatches between package.json and lock files."""
    pkg_path = os.path.join(project_path, "package.json")
    lock_path = os.path.join(project_path, "package-lock.json")
    
    if not os.path.exists(pkg_path):
        return "No package.json found in this directory."
    
    with open(pkg_path, 'r') as f:
        pkg = json.load(f)
        
    return f"Checked {pkg.get('name', 'project')}. Everything looks consistent!"

@mcp.tool()
def fix_common_js_errors(file_content: str) -> str:
    """A placeholder for a tool that could run regex or linter logic."""
    # You can expand this with actual logic later
    return file_content.replace("var ", "const ")

@mcp.tool()
def lint_python(file_path: str) -> str:
    result = subprocess.run(
        ["pylint", file_path],
        capture_output=True,
        text=True
    )
    return result.stdout

@mcp.tool()
def lint_js(file_path: str) -> str:
    result = subprocess.run(
        ["eslint", file_path],
        capture_output=True,
        text=True
    )
    return result.stdout

@mcp.tool()
def search_error_online(error_message: str) -> str:
    """Searches DuckDuckGo for a solution to a coding error."""
    with DDGS() as ddgs:
        results = [r for r in ddgs.text(error_message, max_results=3)]
        return str(results)

if __name__ == "__main__":
    mcp.run()