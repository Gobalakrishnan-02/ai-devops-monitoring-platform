
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Check Docker') {
            steps {
                bat '"C:\\Users\\GOVIND KNT\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" --version'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker image'

                bat '"C:\\Users\\GOVIND KNT\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t devops-monitor-app:%BUILD_NUMBER% .\\sample-app'
            }
        }

        stage('Verify Docker Image') {
            steps {
                bat '"C:\\Users\\GOVIND KNT\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" images devops-monitor-app'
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
