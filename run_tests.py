#!/usr/bin/env python3
"""
Test runner script for SauceDemo automation tests
"""
import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and print the result"""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        print("STDOUT:")
        print(result.stdout)
        if result.stderr:
            print("STDERR:")
            print(result.stderr)
        print(f"Return code: {result.returncode}")
        return result.returncode == 0
    except Exception as e:
        print(f"Error running command: {e}")
        return False

def main():
    """Main test runner function"""
    # Change to project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    
    # Python executable path
    python_exe = "C:/Users/kiran/AppData/Local/Microsoft/WindowsApps/python3.13.exe"
    
    print("SauceDemo Playwright Test Runner")
    print("================================")
    
    # Run Page Object Model test
    pom_success = run_command(
        f"{python_exe} -m pytest tests/test_saucedemo_pom.py -v --tb=short",
        "Page Object Model Test"
    )
    
    # Run BDD test
    bdd_success = run_command(
        f"{python_exe} -m pytest tests/test_saucedemo_bdd.py -v --tb=short",
        "BDD Test"
    )
    
    # Summary
    print(f"\n{'='*50}")
    print("TEST SUMMARY")
    print(f"{'='*50}")
    print(f"Page Object Model Test: {'PASSED' if pom_success else 'FAILED'}")
    print(f"BDD Test: {'PASSED' if bdd_success else 'FAILED'}")
    
    if pom_success and bdd_success:
        print("\nAll tests passed! ✅")
        return 0
    else:
        print("\nSome tests failed! ❌")
        return 1

if __name__ == "__main__":
    sys.exit(main())
