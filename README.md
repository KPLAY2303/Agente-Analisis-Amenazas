 Agente de Análisis de Amenazas con IA

Este repositorio contiene un workflow automatizado desarrollado en n8n para la identificación y análisis de amenazas informáticas utilizando Inteligencia Artificial.

 Características
- Agente de IA: Utiliza un modelo local (Qwen 2.5 vía Ollama) para razonar sobre la amenaza.
- Herramientas (Tools): El agente consulta una lista negra interna para verificar la reputación de la IP.
- Salida Estructurada: Genera respuestas en formato JSON para facilitar su integración con otros sistemas (SIEM, SOAR).

 Cómo ejecutarlo
1. Importa el archivo `workflow.json` en tu instancia de n8n.
2. Asegúrate de tener Ollama corriendo con el modelo `qwen2.5:7b`.
3. Ejecuta el script de prueba enviando una petición POST al Webhook.
