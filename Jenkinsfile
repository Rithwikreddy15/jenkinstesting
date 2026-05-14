pipeline {
    agent any

    stages {

        stage('Clone Project') {
            steps {
                git 'https://gitlab1.rpsconsulting.in/25SUB5934_U23/zenkintesting'
            }
        }

        stage('Create Virtual Environment') {
            steps {
                bat 'python -m venv venv'
            }
        }

        stage('Install Ticket Dependencies') {
            steps {
                dir('ticketservices') {
                    bat '..\\venv\\Scripts\\pip install -r requirements.txt'
                }
            }
        }

        stage('Install User Dependencies') {
            steps {
                dir('userservices') {
                    bat '..\\venv\\Scripts\\pip install -r requirements.txt'
                }
            }
        }

        stage('Run Ticket Service') {
            steps {
                dir('ticketservices') {
                    bat 'start ..\\venv\\Scripts\\python ticket.py'
                }
            }
        }

        stage('Run User Service') {
            steps {
                dir('userservices') {
                    bat 'start ..\\venv\\Scripts\\python user.py'
                }
            }
        }

    }
}