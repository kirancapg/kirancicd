#!/usr/bin/env python3
"""
Jenkins Pipeline Verification Script
Tests if the environment is ready for Jenkins execution
"""
import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Run a command and return success status"""
    print(f"\n🔍 {description}")
    print(f"Command: {command}")
    print("-" * 50)
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ SUCCESS")
            if result.stdout.strip():
                print(f"Output: {result.stdout.strip()}")
            return True
        else:
            print(f"❌ FAILED (return code: {result.returncode})")
            if result.stderr.strip():
                print(f"Error: {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f"❌ EXCEPTION: {e}")
        return False

def check_file_exists(file_path, description):
    """Check if a file exists"""
    print(f"\n📁 {description}")
    print(f"Path: {file_path}")
    print("-" * 50)
    
    if Path(file_path).exists():
        print("✅ EXISTS")
        return True
    else:
        print("❌ NOT FOUND")
        return False

def main():
    """Main verification function"""
    print("🚀 Jenkins Pipeline Environment Verification")
    print("=" * 60)
    
    checks = []
    
    # Check Python
    checks.append(run_command("python --version", "Python Installation"))
    
    # Check pip
    checks.append(run_command("python -m pip --version", "Pip Installation"))
    
    # Check git
    checks.append(run_command("git --version", "Git Installation"))
    
    # Check if we can install requirements
    checks.append(run_command("python -m pip install -r requirements.txt --dry-run", "Requirements Check"))
    
    # Check Playwright installation capability
    checks.append(run_command("python -c \"import playwright; print('Playwright import OK')\"", "Playwright Module"))
    
    # Check if we can run pytest
    checks.append(run_command("python -m pytest --version", "Pytest Installation"))
    
    # Check critical files
    checks.append(check_file_exists("Jenkinsfile", "Jenkins Pipeline File"))
    checks.append(check_file_exists("requirements.txt", "Python Requirements"))
    checks.append(check_file_exists("pytest.ini", "Pytest Configuration"))
    checks.append(check_file_exists("environment.properties", "Allure Environment"))
    checks.append(check_file_exists("tests/test_saucedemo_pom.py", "POM Test File"))
    checks.append(check_file_exists("tests/test_saucedemo_bdd.py", "BDD Test File"))
    
    # Summary
    passed = sum(checks)
    total = len(checks)
    
    print(f"\n{'='*60}")
    print("📊 VERIFICATION SUMMARY")
    print(f"{'='*60}")
    print(f"Passed: {passed}/{total}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("\n🎉 ALL CHECKS PASSED!")
        print("✅ Environment is ready for Jenkins pipeline")
        print("\nNext steps:")
        print("1. Push code to GitHub")
        print("2. Set up Jenkins pipeline")
        print("3. Configure Jenkins plugins")
        print("4. Run the pipeline")
    else:
        print(f"\n⚠️  {total-passed} CHECKS FAILED!")
        print("❌ Environment needs attention before Jenkins deployment")
        print("\nPlease fix the failed checks above before proceeding.")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
