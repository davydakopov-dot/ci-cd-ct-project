pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t ml-prediction-app:${BUILD_NUMBER} .'
            }
        }

        stage('Test') {
            steps {
                sh 'docker run --rm ml-prediction-app:${BUILD_NUMBER} pytest -v'
            }
        }
    }

    post {
        always {
            echo 'CI Pipeline завершено'
        }
    }
}
