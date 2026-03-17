pipeline {
    agent any

    stages {

        stage('Clone Code') {
            steps {
                echo 'Cloning code from GitHub'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t devops-demo .'
            }
        }

        stage('Run Container') {
            steps {
                sh 'docker run devops-demo'
            }
        }
    }
}
