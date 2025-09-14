# Buenas prácticas, evaluación y recursos

## Evaluación rápida
- Para clasificación: `accuracy`, `f1`, `precision`, `recall` (usa `evaluate` + `scikit-learn`).
- Para generación: considera `BLEU`, `ROUGE`, `BERTScore` (según tarea).
- Siempre guarda una muestra de validación manual para inspección cualitativa.

## Ética y responsabilidad
- Conoce el dataset y sus sesgos.
- Evita desplegar modelos sin *guardrails* (filtros, moderación).
- Informa claramente limitaciones y *intended use*.

## Optimización práctica
- Usa **PEFT/LoRA** para reducir VRAM/tiempos.
- Congela capas y haz entrenamiento por etapas.
- Revisa *learning rate*, *batch size*, *warmup*, *gradient accumulation*.

## Recursos
- Hugging Face Course (gratuito)
- Model Hub y Datasets Hub
- Gradio + Spaces
- Vertex AI Docs (Custom/Endpoints/Pipelines)
