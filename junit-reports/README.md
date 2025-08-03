# JUnit Reports Directory
This directory will contain JUnit XML test reports generated during Jenkins pipeline execution.

Files generated here:
- pom-results.xml (Page Object Model test results)
- bdd-results.xml (BDD test results)  
- working-results.xml (Direct API test results)

These XML files are used by Jenkins to:
- Display test results in the UI
- Generate trend reports
- Send email notifications
- Track test history
