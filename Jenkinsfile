
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\DIEGO\\AppData\\Local\\Programs\\Python\\Python311\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'Repositorio descargado correctamente'
            }
        }

        stage('Verificar proyecto') {
            steps {
                echo 'Verificando archivos del proyecto'
                bat 'dir'
                bat 'dir notebook'
            }
        }

        stage('Verificar Python') {
            steps {
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m pip --version'
            }
        }

        stage('Instalar dependencias') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Verificar codigo Python') {
            steps {
                bat '"%PYTHON%" -m compileall -q notebook'
                echo 'Sintaxis de Python verificada'
            }
        }

        stage('Finalizado') {
            steps {
                echo 'Pipeline ejecutado correctamente'
            }
        }
    }

    post {
        success {
            echo 'Proyecto MongoDB verificado correctamente'
        }

        failure {
            echo 'Error durante la ejecucion del pipeline'
        }
    }
}
