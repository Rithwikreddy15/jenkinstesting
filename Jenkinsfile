// pipeline {
//     agent any

//     stages {

//         stage('Clone Project') {
//             steps {
//                 git 'https://github.com/Rithwikreddy15/jenkinstesting'
//             }
//         }

//         stage('Create Virtual Environment') {
//             steps {
//                 bat 'python -m venv venv'
//             }
//         }

//         stage('Install Ticket Dependencies') {
//             steps {
//                 dir('ticketservices') {
//                     bat '..\\venv\\Scripts\\pip install -r requirements.txt'
//                 }
//             }
//         }

//         stage('Install User Dependencies') {
//             steps {
//                 dir('userservices') {
//                     bat '..\\venv\\Scripts\\pip install -r requirements.txt'
//                 }
//             }
//         }

//         stage('Run Ticket Service') {
//             steps {
//                 dir('ticketservices') {
//                     bat 'start ..\\venv\\Scripts\\python ticket.py'
//                 }
//             }
//         }

//         stage('Run User Service') {
//             steps {
//                 dir('userservices') {
//                     bat 'start ..\\venv\\Scripts\\python user.py'
//                 }
//             }
//         }

//     }
// }


pipeline {
    agent any

    stages {

        stage('Check Docker') {
            steps {
                bat 'docker --version'
            }
        }

        stage('Build Containers') {
            steps {
                bat 'docker compose build'
            }
        }

        stage('Start Containers') {
            steps {
                bat 'docker compose up -d'
            }
        }

        stage('Check Running Containers') {
            steps {
                bat 'docker ps'
            }
        }

    }
}