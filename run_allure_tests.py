#!/usr/bin/env python3
"""
Allure Report Generator for SauceDemo Tests
"""
import subprocess
import sys
import os
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and return success status"""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.stdout:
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

def clean_directories():
    """Clean previous test results and reports"""
    print("🧹 Cleaning previous results...")
    
    if os.path.exists("allure-results"):
        shutil.rmtree("allure-results")
        print("✓ Removed old allure-results")
    
    if os.path.exists("allure-report"):
        shutil.rmtree("allure-report")
        print("✓ Removed old allure-report")
    
    os.makedirs("allure-results", exist_ok=True)
    print("✓ Created fresh allure-results directory")

def copy_environment_file():
    """Copy environment.properties to allure-results"""
    try:
        shutil.copy("environment.properties", "allure-results/")
        print("✓ Copied environment.properties to allure-results")
    except Exception as e:
        print(f"⚠️  Could not copy environment file: {e}")

def run_tests():
    """Run all tests with Allure reporting"""
    python_exe = "python"
    
    tests_to_run = [
        ("tests/test_saucedemo_pom.py::test_sauce_labs_backpack_manual", "POM Manual Test"),
        ("tests/test_saucedemo_bdd.py", "BDD Test"),
        ("test_working.py::test_saucedemo_product_verification", "Working Direct API Test")
    ]
    
    all_passed = True
    
    for test_path, test_name in tests_to_run:
        command = f"{python_exe} -m pytest {test_path} -v --alluredir=allure-results"
        success = run_command(command, f"Running {test_name}")
        if not success:
            print(f"❌ {test_name} failed")
            all_passed = False
        else:
            print(f"✅ {test_name} passed")
    
    return all_passed

def generate_report():
    """Generate Allure HTML report"""
    print("\n📊 Generating Allure HTML Report...")
    
    # Try different ways to run allure
    allure_commands = [
        "allure generate allure-results -o allure-report --clean",
        "npx allure generate allure-results -o allure-report --clean",
        "java -jar allure-commandline.jar generate allure-results -o allure-report --clean"
    ]
    
    for command in allure_commands:
        print(f"Trying: {command}")
        success = run_command(command, "Generate Allure Report")
        if success:
            print("✅ Allure report generated successfully!")
            return True
    
    print("❌ Failed to generate Allure report with all methods")
    print("\n📋 To generate report manually:")
    print("1. Install Allure CLI:")
    print("   npm install -g allure-commandline")
    print("2. Generate report:")
    print("   allure generate allure-results -o allure-report --clean")
    print("3. Serve report:")
    print("   allure serve allure-results")
    
    return False

def open_report():
    """Open the generated report"""
    report_path = Path("allure-report/index.html")
    
    if report_path.exists():
        print(f"\n🌐 Opening report: {report_path.absolute()}")
        
        try:
            # Try to open with allure serve (preferred)
            success = run_command("allure open allure-report", "Open with Allure CLI")
            if success:
                return True
        except:
            pass
        
        try:
            # Fallback to system browser
            import webbrowser
            webbrowser.open(f"file://{report_path.absolute()}")
            print("✅ Report opened in default browser")
            return True
        except Exception as e:
            print(f"❌ Could not open report automatically: {e}")
            print(f"📁 Please open manually: {report_path.absolute()}")
            return False
    else:
        print("❌ Report file not found")
        return False

def main():
    """Main function"""
    print("🚀 SauceDemo Allure Report Generator")
    print("=" * 50)
    
    # Change to project directory
    project_dir = Path(__file__).parent
    os.chdir(project_dir)
    
    # Step 1: Clean previous results
    clean_directories()
    
    # Step 2: Copy environment file
    copy_environment_file()
    
    # Step 3: Run tests
    print("\n🧪 Running Tests with Allure...")
    tests_passed = run_tests()
    
    # Step 4: Generate report
    if Path("allure-results").exists() and any(Path("allure-results").iterdir()):
        report_generated = generate_report()
        
        if report_generated:
            # Step 5: Open report
            open_report()
        
        # Summary
        print(f"\n{'='*50}")
        print("📊 SUMMARY")
        print(f"{'='*50}")
        print(f"Tests Passed: {'✅' if tests_passed else '❌'}")
        print(f"Report Generated: {'✅' if report_generated else '❌'}")
        
        if report_generated:
            print(f"📁 Report Location: {Path('allure-report').absolute()}")
            print("🌐 Open report with: allure open allure-report")
        
        return 0 if (tests_passed and report_generated) else 1
    else:
        print("❌ No test results found in allure-results directory")
        return 1

if __name__ == "__main__":
    sys.exit(main())
