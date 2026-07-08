// ============================================================
// FoodGorilla — CI/CD Pipeline (Phase 2 foundation)
//
// Watches the `develop` integration branch: every merge triggers
// Build → Test → Deploy against the three Docker tiers.
// Requires a Jenkins agent with Docker and Docker Compose installed.
// ============================================================

pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo "Building branch: ${env.BRANCH_NAME}"
            }
        }

        stage('Build') {
            steps {
                echo 'Building all three tiers as Docker images...'
                sh 'docker compose build'
            }
        }

        stage('Test — Backend Unit Tests') {
            steps {
                echo 'Running pytest inside the backend image...'
                // Runs the test suite in a throwaway container so the
                // pipeline never depends on the agent having Python.
                sh 'docker compose run --rm --no-deps backend pytest tests/ -v'
            }
        }

        stage('Test — Frontend Build Check') {
            steps {
                echo 'Verifying the frontend production build compiles...'
                sh 'docker compose run --rm --no-deps frontend npm run build'
            }
        }

        stage('Deploy') {
            when {
                // Only auto-deploy from the integration branch
                branch 'develop'
            }
            steps {
                echo 'Deploying the three-tier stack...'
                sh 'docker compose up -d'
                sh 'docker compose ps'
            }
        }
    }

    post {
        success {
            echo 'Pipeline succeeded — develop is green.'
        }
        failure {
            echo 'Pipeline failed — check the stage logs above.'
        }
        always {
            // Clean up throwaway test containers, keep deployed stack
            sh 'docker compose rm -f -s -v backend-test 2>/dev/null || true'
        }
    }
}
