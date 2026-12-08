# ML Prediction Service

A simple machine learning prediction service using FastAPI and Scikit-learn.

## Run with Docker

docker build -t ml-prediction-app .
docker run -d --name ml-app -p 8000:8000 ml-prediction-app

## Prediction

GET http://localhost:8000/predict/11

## Tests

docker run --rm ml-prediction-app pytest -v

## CI Verification
This change verifies automatic GitHub Actions execution on Pull Requests.


CI/CD pipeline configured with Gitea and Jenkins.
