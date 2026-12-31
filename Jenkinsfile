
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
                bat 'dir notebook'
            }
        }

        stage('Instalar dependencias') {
            steps {
                echo 'Instalando dependencias de Python'
                bat 'python -m pip install --upgrade pip'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Verificar codigo Python') {
            steps {
                echo 'Comprobando sintaxis de los archivos Python'
                bat 'python -m compileall notebook'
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
            echo 'El proyecto MongoDB paso las verificaciones'
        }

        failure {
            echo 'Se produjo un error durante el pipeline'
        }
    }
}

