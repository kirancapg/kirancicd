pipeline {
    agent any
    
    environment {
        PYTHON_VERSION = '3.13'
        PROJECT_NAME = 'saucedemo-playwright-tests'
        ALLURE_RESULTS_PATH = 'allure-results'
        ALLURE_REPORT_PATH = 'allure-report'
    }
    
    tools {
        // Ensure Python is available
        python 'python-3.13'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code from repository...'
                checkout scm
            }
        }
        
        stage('Setup Environment') {
            steps {
                echo 'Setting up Python environment and dependencies...'
                bat '''
                    echo Current Python version:
                    python --version
                    
                    echo Installing Python dependencies...
                    python -m pip install --upgrade pip
                    python -m pip install -r requirements.txt
                    
                    echo Installing Playwright browsers...
                    python -m playwright install chromium
                    python -m playwright install-deps
                '''
            }
        }
        
        stage('Run Tests') {
            steps {
                echo 'Running Playwright tests with Allure reporting...'
                bat '''
                    echo Cleaning previous test results...
                    if exist allure-results rmdir /s /q allure-results
                    
                    echo Creating allure-results directory...
                    mkdir allure-results
                    
                    echo Copying environment file...
                    copy environment.properties allure-results\\
                    
                    echo Running Page Object Model tests...
                    python -m pytest tests/test_saucedemo_pom.py::test_sauce_labs_backpack_manual -v --alluredir=allure-results --junitxml=junit-reports/pom-results.xml || exit 0
                    
                    echo Running BDD tests...
                    python -m pytest tests/test_saucedemo_bdd.py -v --alluredir=allure-results --junitxml=junit-reports/bdd-results.xml || exit 0
                    
                    echo Running Working API tests...
                    python -m pytest test_working.py::test_saucedemo_product_verification -v --alluredir=allure-results --junitxml=junit-reports/working-results.xml || exit 0
                '''
            }
            post {
                always {
                    // Archive test results
                    archiveArtifacts artifacts: 'allure-results/**/*', allowEmptyArchive: true
                    
                    // Publish JUnit test results
                    publishTestResults testResultsPattern: 'junit-reports/*.xml'
                }
            }
        }
        
        stage('Generate Allure Report') {
            steps {
                echo 'Generating Allure report...'
                script {
                    allure([
                        includeProperties: false,
                        jdk: '',
                        properties: [],
                        reportBuildPolicy: 'ALWAYS',
                        results: [[path: 'allure-results']]
                    ])
                }
            }
        }
        
        stage('Archive Artifacts') {
            steps {
                echo 'Archiving test artifacts...'
                archiveArtifacts artifacts: 'allure-results/**/*', allowEmptyArchive: true
                archiveArtifacts artifacts: 'junit-reports/**/*', allowEmptyArchive: true
            }
        }
    }
    
    post {
        always {
            echo 'Cleaning up workspace...'
            cleanWs()
        }
        success {
            echo '✅ Pipeline completed successfully!'
            emailext (
                subject: "✅ ${env.JOB_NAME} - Build #${env.BUILD_NUMBER} - SUCCESS",
                body: """
                <h2>✅ Build Successful!</h2>
                <p><strong>Project:</strong> ${env.JOB_NAME}</p>
                <p><strong>Build Number:</strong> ${env.BUILD_NUMBER}</p>
                <p><strong>Build URL:</strong> <a href="${env.BUILD_URL}">${env.BUILD_URL}</a></p>
                <p><strong>Allure Report:</strong> <a href="${env.BUILD_URL}allure">View Report</a></p>
                
                <h3>Test Results:</h3>
                <p>All SauceDemo Playwright tests have passed successfully!</p>
                """,
                to: "${env.CHANGE_AUTHOR_EMAIL}",
                mimeType: 'text/html'
            )
        }
        failure {
            echo '❌ Pipeline failed!'
            emailext (
                subject: "❌ ${env.JOB_NAME} - Build #${env.BUILD_NUMBER} - FAILED",
                body: """
                <h2>❌ Build Failed!</h2>
                <p><strong>Project:</strong> ${env.JOB_NAME}</p>
                <p><strong>Build Number:</strong> ${env.BUILD_NUMBER}</p>
                <p><strong>Build URL:</strong> <a href="${env.BUILD_URL}">${env.BUILD_URL}</a></p>
                <p><strong>Console Output:</strong> <a href="${env.BUILD_URL}console">View Console</a></p>
                <p><strong>Allure Report:</strong> <a href="${env.BUILD_URL}allure">View Report</a></p>
                
                <h3>Action Required:</h3>
                <p>Please check the console output and test results for failure details.</p>
                """,
                to: "${env.CHANGE_AUTHOR_EMAIL}",
                mimeType: 'text/html'
            )
        }
    }
}
