# ML Deployments

An end-to-end ML engineering project demonstrating how to take a machine learning model from code to a running web service:

**train a model → package it → serve it through a REST API → put it in a container → deploy it with CI/CD**

The main example predicts **house sale prices** (Lasso regression). A second example predicts **Titanic survival** (logistic regression).

## What’s inside

| Folder | What it is |
|---|---|
| `production_model_package/` | House price model as an installable Python package |
| `serve_and_deploy_via_REST_API/` | FastAPI service that serves the model |
| `deploying_with_containers/` | The same API with a Dockerfile, plus a copy of the model package for publishing |
| `Titanic_dataset/` | Titanic model package |
| `.circleci/` | CI/CD pipeline |

**New here?** Follow the Quick start: you will have a working API on your computer.

## Quick start

You need **Python 3.11** and **Git**. No accounts or API keys are required.

### 1. Get the code and create a virtual environment

```bash
git clone [https://github.com/dkapro/ML_deployments.git](https://github.com/dkapro/ML_deployments.git)
cd ML_deployments/deploying_with_containers/houseprice_api
python -m venv venv
source venv/bin/activate        # Windows PowerShell: venv\Scripts\Activate.ps1
