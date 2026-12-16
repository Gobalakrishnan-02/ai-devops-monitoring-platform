
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker image'

                bat 'docker build -t devops-monitor-app:%BUILD_NUMBER% .\\sample-app'
            }
        }

        stage('Verify Docker Image') {
            steps {
                echo 'Verifying Docker image'

                bat 'docker images devops-monitor-app'
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed successfully!'
        }

        failure {
            echo 'CI Pipeline failed. Check the console output.'
        }
    }
}
