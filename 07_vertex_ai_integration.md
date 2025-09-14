# Integración con Google Cloud Vertex AI (Guía rápida)

> Objetivo: empaquetar tu modelo/demo y ejecutarlo en Vertex AI usando **Custom Training/Prediction** o **Endpoints** con contenedores personalizados.

## 0) Prerrequisitos
- Proyecto en GCP con **Vertex AI** habilitado.
- `gcloud` autenticado: `gcloud auth login` y `gcloud config set project <PROJECT_ID>`.
- Bucket en GCS: `gsutil mb -l EU gs://<YOUR_BUCKET>`.

## 1) Empaqueta tu servicio (FastAPI/Gradio/Flask)
- Crea un `Dockerfile` (CPU o GPU) con `transformers`, `torch`, etc.
- Expón un endpoint HTTP (por ejemplo `/predict`).

### Dockerfile (CPU – ejemplo base)
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

> Para GPU usa una base `nvidia/cuda` e instala `torch` con CUDA.

## 2) Subir imagen a Artifact Registry
```bash
gcloud artifacts repositories create hf-workshop --repository-format=docker --location=europe-west1
gcloud auth configure-docker europe-west1-docker.pkg.dev
PROJECT_ID=$(gcloud config get-value project)
IMAGE=europe-west1-docker.pkg.dev/$PROJECT_ID/hf-workshop/hf-demo:latest
docker build -t $IMAGE .
docker push $IMAGE
```

## 3) Desplegar como Endpoint (Managed Endpoint)
```bash
REGION=europe-west1
gcloud ai endpoints create --region=$REGION --display-name="hf-demo-endpoint"
ENDPOINT_ID=$(gcloud ai endpoints list --region=$REGION --format="value(name)")
gcloud ai models upload --region=$REGION --display-name="hf-demo-model"   --container-image-uri=$IMAGE
MODEL_ID=$(gcloud ai models list --region=$REGION --format="value(name)" --filter="displayName=hf-demo-model")
gcloud ai endpoints deploy-model $ENDPOINT_ID --region=$REGION   --model=$MODEL_ID --display-name="hf-demo-deployed" --traffic-split=0=100
```

## 4) Inference
- Llama al endpoint REST con JSON. Ejemplo (Python/requests):
```python
import requests, json
url = "https://<ENDPOINT_HOST>/v1/projects/<PROJECT_ID>/locations/europe-west1/endpoints/<ENDPOINT_ID>:predict"
payload = {"instances": [{"text":"Hello Vertex!"}]}
headers = {"Authorization": "Bearer <ACCESS_TOKEN>"}
r = requests.post(url, headers=headers, data=json.dumps(payload))
print(r.json())
```

> Genera el token con `gcloud auth print-access-token` (para pruebas).

## 5) Alternativas
- **Batch Prediction** sobre grandes volúmenes.
- **Vertex AI Pipelines** para MLOps (entrenamiento → evaluación → despliegue).
- **Model Garden** / **Model Registry** para versionado.

## Tips
- Empieza con **CPU** si tu carga es ligera (pipelines/pequeños).
- Usa **A100/L4** solo si necesitas generación pesada o LoRA inference con modelos grandes.
- Activa **autoscaling** para ahorrar costes.
