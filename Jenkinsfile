pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Repositorio descargado correctamente'
            }
        }

        stage('Verificar Python') {
            steps {
                bat 'python --version'
                bat 'pip --version'
            }
        }

        stage('Instalar dependencias') {
            steps {
                script {
                    if (fileExists('requirements.txt')) {
                        bat 'python -m pip install -r requirements.txt'
                    } else {
                        echo 'No se encontró requirements.txt. Se omite la instalación.'
                    }
                }
            }
        }

        stage('Verificar archivos') {
            steps {
                bat 'dir'
                bat 'python -m compileall -q .'
                echo 'Archivos Python verificados correctamente'
            }
        }

        stage('Ejecutar pruebas') {
            steps {
                script {
                    if (fileExists('tests')) {
                        bat 'python -m unittest discover -s tests -p "test_*.py"'
                    } else {
                        echo 'No existe la carpeta tests. No hay pruebas automatizadas para ejecutar.'
                    }
                }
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
            echo 'El proyecto MongoDB pasó las verificaciones.'
        }

        failure {
            echo 'El pipeline presentó un error. Revisar la consola de Jenkins.'
        }
    }
}
