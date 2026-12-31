# Flask delivery with Jenkins and Docker

[![Checks](https://github.com/christalselvin/DevOps-CI-CD-Pipeline-with-Jenkins-Docker-and-Flask/actions/workflows/checks.yml/badge.svg)](https://github.com/christalselvin/DevOps-CI-CD-Pipeline-with-Jenkins-Docker-and-Flask/actions/workflows/checks.yml)

A small CI/CD lab that builds a tagged image, checks the Flask response and starts a demo container on the Jenkins agent.

```mermaid
flowchart TD
A[Jenkins checkout] --> B[Docker build]
B --> C[Flask smoke test]
C --> D[Local container]
```

## Run locally

From the repository root with Docker running, build the image and start the demo.

```sh
docker build -t devops-flask-app:local .
docker run --rm -p 127.0.0.1:5000:5000 devops-flask-app:local
```

In a second terminal, run `curl -fsS http://127.0.0.1:5000/`. Expect **DevOps CI/CD Project Running**. Stop the foreground container with Ctrl+C before using the same port for Jenkins.

## Configure Jenkins

1. Use a dedicated Linux agent with Git, Docker, curl and a free local port 5000. The Docker daemon must run on the agent host.
2. Create a Pipeline job using **Pipeline script from SCM**. Select Git, this repository and the main branch.
3. Set the script path to [jenkinsfile](jenkinsfile) in lowercase. Choose **Build Now**. Automatic builds require a separately configured trigger.

| Stage | Check |
| --- | --- |
| Checkout | Use the revision selected by Jenkins. |
| Build | Install dependencies from `requirement.txt` and tag the image with the build number. |
| Smoke test | Use Flask's test client inside the image to check HTTP status and body. |
| Run demo | Replace the previous demo from the same job and check the loopback endpoint with curl. |

The demo uses Flask's development server. It stays on the agent after a successful build. Run `docker logs christal-flask-demo` to investigate startup failures.

[Christal Selvin · DevOps portfolio](https://github.com/christalselvin)
