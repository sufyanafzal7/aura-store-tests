pipeline {
    agent any
    stages {
        stage('Checkout Tests') {
            steps {
                git branch: 'main', url: 'https://github.com/sufyanafzal7/aura-store-tests.git'
            }
        }
        stage('Run Selenium Tests') {
            steps {
                sh '''
                    docker run --rm \
                        --network host \
                        -v $(pwd):/workspace \
                        -w /workspace \
                        markhobson/maven-chrome:jdk-11 \
                        mvn test -Dapp.url=http://98.87.167.56
                '''
            }
        }
    }
    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'target/surefire-reports/*.xml'
        }
    }
}
