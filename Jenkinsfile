pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'Repositorio descargado correctamente'
            }
        }

        stage('Verificar proyecto') {
            steps {
                echo 'Verificando archivos del proyecto MongoDB'
                bat 'dir'
            }
        }

        stage('Finalizado') {
            steps {
                echo 'Pipeline ejecutado correctamente'
            }
        }
    }
}
