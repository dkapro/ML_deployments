# ML Deployments

A learning project that shows how to take a machine learning model from code to a running web service:

**train a model → package it → serve it through a REST API → put it in a container → deploy it with CI/CD**

The main example predicts **house sale prices** (Lasso regression). A second example predicts **Titanic survival** (logistic regression).

## What’s inside

| Folder | What it is |
|---|---|
| `production_model_package/` | House price model as an installable Python package |
| `serve_and_deploy_via_REST_API/` | FastAPI service that serves the model |
| `deploying_with_containers/` | The same API with a Dockerfile, plus a copy of the model package for publishing |
| `Titanic_dataset/` | Titanic model package (see [Known issues](#known-issues)) |
| `.circleci/` | CI/CD pipeline |

**New here?** Follow the Quick start: you will have a working API on your computer.

## Quick start

You need **Python 3.11** and **Git**. No accounts or API keys are required.

### 1. Get the code and create a virtual environment

```bash
git clone https://github.com/dkapro/ML_deployments.git
cd ML_deployments/deploying_with_containers/houseprice_api
python -m venv venv
source venv/bin/activate        # Windows PowerShell: venv\Scripts\Activate.ps1
```

### 2. Install the model and the API

The trained model is included as a ready-made file in `local_wheels/`. Install it **first**:

```bash
pip install local_wheels/dkapro_regression_model-0.0.1-py3-none-any.whl
pip install -r requirements.txt
```

You may see warnings that mention `${PIP_EXTRA_INDEX_URL}`. They are harmless here.

### 3. Start the server

```bash
uvicorn app.main:app --port 8001
```

Open **http://localhost:8001/docs**. You can try every endpoint right in the browser.

## Using the API

| Method | URL | What it does |
|---|---|---|
| GET | `/` | Welcome page |
| GET | `/api/v1/health` | API name, API version, model version |
| POST | `/api/v1/predict` | Predicted prices for one or more houses |

The easiest way to get a prediction:

1. Open `/docs`.
2. Click **POST /api/v1/predict**, then **Try it out**.
3. Keep the example house and click **Execute**.

Response:

```json
{
  "errors": null,
  "version": "0.0.1",
  "predictions": [113422.55]
}
```

(The number is shortened here.) Send all the house fields, as in the example. A request with only a few fields returns a server error.

## How the model works

1. **Data:** the Kaggle competition [House Prices: Advanced Regression Techniques](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques).
2. **Preprocessing:** fill missing values, turn the remodel year into “years before the sale”, log-transform skewed numbers, encode text categories as numbers, scale everything to 0–1.
3. **Model:** Lasso regression trained on the logarithm of the price. Predictions are converted back to normal prices.

All steps live in one scikit-learn pipeline (`pipeline.py`), so training and prediction process data the same way. Features and settings are in `config.yml`.

## Train and test the model yourself

Start from the repository root, in a new virtual environment:

```bash
cd production_model_package
pip install -r requirements/test_requirements.txt
```

Linux / macOS:

```bash
export PYTHONPATH=. PYTHONHASHSEED=0
python regression_model/train_pipeline.py
pytest tests
```

Windows PowerShell:

```powershell
$env:PYTHONPATH="."; $env:PYTHONHASHSEED="0"
python regression_model/train_pipeline.py
pytest tests
```

Training saves the model to `regression_model/trained_models/`.

## Run the API tests

In the Quick start environment, inside `deploying_with_containers/houseprice_api`:

```bash
pip install -r test_requirements.txt
python -m pytest app/tests
```

## CI/CD

CircleCI runs the pipeline described in `.circleci/config.yml`:

| Job | When | What it does |
|---|---|---|
| `test_app` | Branch pushes | Tests the API |
| `deploy_app_container_via_railway` | `main` and `demo` branches, after tests pass | Deploys the container to Railway |
| `test_and_upload_regression_model` | Git tags | Downloads data, trains the model, uploads the package to Gemfury |

To run it in your own fork, set these environment variables in CircleCI:

| Variable | Used for |
|---|---|
| `KAGGLE_USERNAME`, `KAGGLE_KEY` | Downloading the dataset |
| `GEMFURY_PUSH_URL` | Uploading the model package |
| `PIP_EXTRA_INDEX_URL` | Installing the model package from your private index |
| `RAILWAY_TOKEN` | Deploying to Railway |

## Docker

The image installs the model from a private package index, so you need your own index URL:

```bash
cd deploying_with_containers
docker build --build-arg PIP_EXTRA_INDEX_URL="<your-index-url>" -t houseprice-api .
docker run -p 8001:8001 -e PORT=8001 houseprice-api
```

## Known issues

- **Titanic package:** prediction fails with an `ImportError`. In `classification_model/processing/validation.py`, rename `validat_inputs` to `validate_inputs`.
- **`tox` does not run model tests:** the model `tox.ini` files use `command =` instead of `commands =`. Use the manual steps above.

## Tech stack

Python 3.11 · scikit-learn · Feature-engine · pandas · Pydantic · FastAPI · pytest · tox · Docker · CircleCI · Railway · Gemfury
