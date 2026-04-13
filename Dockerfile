# ─────────────────────────────────────────────────────────────────────────────
# Dockerfile – Jenkins + Python environment for Wine Quality ML pipeline
# Author : Karri Lakshmi Narasimha Reddy  |  Roll No: 2022BCS0028
# ─────────────────────────────────────────────────────────────────────────────

FROM jenkins/jenkins:lts-jdk17

# Switch to root so we can install system packages
USER root

# ── System dependencies ───────────────────────────────────────────────────────
RUN apt-get update && apt-get install -y --no-install-recommends \
        python3 \
        python3-pip \
        python3-venv \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Make `python` and `pip` resolve to Python 3
RUN ln -sf /usr/bin/python3 /usr/bin/python \
 && ln -sf /usr/bin/pip3    /usr/bin/pip

# ── Pre-install Python ML libraries system-wide (speeds up pipeline) ──────────
RUN pip install --no-cache-dir --break-system-packages \
        pandas \
        scikit-learn

# ── Drop back to the Jenkins user for security ────────────────────────────────
USER jenkins

# Skip the Jenkins setup wizard (convenient for local dev)
ENV JAVA_OPTS="-Djenkins.install.runSetupWizard=false"

# Expose Jenkins web UI and agent port
EXPOSE 8080 50000