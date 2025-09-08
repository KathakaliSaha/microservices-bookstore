pipeline {
    agent any
    environment {
        DOCKER_USER = 'kathakali1607'           // Your Docker Hub username
        DOCKER_CREDENTIALS = 'dockerhub-credentials' // Replace with your Jenkins Docker credential ID
    }
    stages {

        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/KathakaliSaha/microservices-bookstore.git'
            }
        }

        stage('Build Docker Images') {
            steps {
                echo "Building Docker images..."
                bat 'docker build -t $DOCKER_USER/book-service:latest ./book-service'
                bat 'docker build -t $DOCKER_USER/user-service:latest ./user-service'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                echo "Pushing Docker images to Docker Hub..."
                withCredentials([usernamePassword(credentialsId: "$DOCKER_CREDENTIALS", usernameVariable: 'USERNAME', passwordVariable: 'PASSWORD')]) {
                    bat 'echo $PASSWORD | docker login -u $USERNAME --password-stdin'
                    bat 'docker push $DOCKER_USER/book-service:latest'
                    bat 'docker push $DOCKER_USER/user-service:latest'
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo "Deploying to Kubernetes..."
                bat 'kubectl apply -f ./kubernetes/bookdeployment.yaml'
                bat 'kubectl apply -f ./kubernetes/bookservice.yaml'
                bat 'kubectl apply -f ./kubernetes/userdeployment.yaml'
                bat 'kubectl apply -f ./kubernetes/userservice.yaml'
            }
        }
    }

    post {
        success {
            echo "Pipeline completed successfully!"
        }
        failure {
            echo "Pipeline failed. Check logs!"
        }
    }
}
