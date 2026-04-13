// ─────────────────────────────────────────────────────────────────────────────
// Jenkinsfile (Declarative Pipeline)
// Wine Quality Regression – Full CI/ML Pipeline
// Author : Karri Lakshmi Narasimha Reddy  |  Roll No: 2022BCS0028
// ─────────────────────────────────────────────────────────────────────────────

pipeline {

    agent any

    environment {
        ARTIFACTS_DIR = 'artifacts'
    }

    stages {

        // ── Stage 1 : Setup ───────────────────────────────────────────────────
        stage('Setup') {
            steps {
                echo '=== Stage 1 | Setup: Installing Python dependencies ==='
                sh '''
                    pip install --no-cache-dir --break-system-packages \
                        pandas \
                        scikit-learn
                '''
            }
        }
        // ── Stage 2 : Train ───────────────────────────────────────────────────
        stage('Train') {
            steps {
                echo '=== Stage 2 | Train: Training wine quality regression model ==='
                sh 'python train.py'
                // train.py prints MSE and R² to stdout; Jenkins captures them
            }
        }

        // ── Stage 3 : Identity ────────────────────────────────────────────────
        stage('Identity') {
            steps {
                echo '========================================================'
                echo '  Name    : Karri Lakshmi Narasimha Reddy'
                echo '  Roll No : 2022BCS0028'
                echo '========================================================'
            }
        }

        // ── Stage 4 : Archive ─────────────────────────────────────────────────
        stage('Archive') {
            steps {
                echo '=== Stage 4 | Archive: Archiving model and metrics as build artifacts ==='
                // Verify artifacts exist before archiving
                sh '''
                    echo "--- Listing artifacts directory ---"
                    ls -lh ${ARTIFACTS_DIR}/
                '''
                // Archive model pickle and metrics JSON as Jenkins build artifacts
                archiveArtifacts artifacts: "${ARTIFACTS_DIR}/wine_model.pkl",  fingerprint: true
                archiveArtifacts artifacts: "${ARTIFACTS_DIR}/metrics.json",    fingerprint: true
                echo '=== Artifacts archived successfully ==='
            }
        }
    }

    // ── Post-build actions ────────────────────────────────────────────────────
    post {
        success {
            echo '✅ Pipeline completed successfully!'
        }
        failure {
            echo '❌ Pipeline failed - check the console output above.'
        }
        always {
            echo '--- Pipeline finished ---'
        }
    }
}