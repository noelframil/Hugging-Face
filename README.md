# Hugging Face Workshop — GDG @ UAM (Universidad Autónoma de Madrid)

Bienvenid@s al taller **Hands‑On** de Hugging Face. Pensado para ejecutarse en **Google Colab** con GPU gratuita y datasets pequeños para iterar rápido.

**Duración sugerida:** ~3 horas

## 🎯 Objetivos
1. Usar modelos preentrenados (NLP y Visión).
2. Hacer fine‑tuning de modelos pequeños/medianos.
3. Aplicar **PEFT/LoRA** para entrenar de forma eficiente.
4. Fine‑tuning de visión con **ViT** (dataset *beans*).
5. Crear una demo con **Gradio** y desplegar en **Hugging Face Spaces**.
6. Integrar modelos en **Google Cloud Vertex AI** (visión general + guía práctica).

## 🧭 Agenda (3h)
- **00. Intro a Hugging Face** (15–20 min) — `01_intro_hf.ipynb`  
- **01. Pipelines & tareas** (20–25 min) — `02_transformers_pipelines.ipynb`  
- **02. Fine‑tuning Text** (25–30 min) — `03_finetune_text_classification.ipynb`  
- **03. PEFT/LoRA** (25–30 min) — `04_peft_lora.ipynb`  
- **04. Fine‑tuning Visión (ViT)** (25–30 min) — `05_vision_finetune_vit.ipynb`  
- **05. Demo & Spaces** (20–25 min) — `06_gradio_spaces_deploy.ipynb`  
- **06. Vertex AI** (15–20 min) — `07_vertex_ai_integration.md`  
- **Q&A + Recursos** (5–10 min) — `08_extra_recursos.md`

> Cada notebook puede ejecutarse **independientemente** en 15–25 minutos.

## 🚀 Cómo usar este repo
1. Abre cada notebook en **Colab** (Archivo → Subir a Colab) o arrastra el `.ipynb` a tu Drive.
2. Activa **GPU** en Colab: `Entorno de ejecución → Cambiar tipo de entorno → GPU`.
3. Ejecuta las celdas en orden. Todos los ejemplos usan **datasets pequeños**.
4. Para la demo, edita `app.py` o usa `06_gradio_spaces_deploy.ipynb` y publícalo en **Hugging Face Spaces**.

## 📦 Contenido
- `README.md` — esta guía + agenda.
- `requirements.txt` — dependencias mínimas.
- `.gitignore` — estándar Python/Jupyter.
- `LICENSE` — MIT.
- `notebooks/` — 6 notebooks numerados (NLP, visión, fine‑tuning, LoRA, demo).
- `07_vertex_ai_integration.md` — guía de integración.
- `08_extra_recursos.md` — evaluación, ética, buenas prácticas.
- `app.py` — demo mínima de **Gradio** lista para Spaces.

## 🔧 Requisitos
- **Colab con GPU** o un entorno local con CUDA.
- Cuenta en **Hugging Face** (para Spaces) y **token** si vas a usar modelos privados.
- Opcional: Proyecto en **Google Cloud** con **Vertex AI** habilitado.

> Última actualización: 2025-09-14.
