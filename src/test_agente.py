import requests
import json

# ==========================================
# Script de prueba de integración
# Proyecto: Agente de Análisis de Amenazas
# ==========================================

# URL del Webhook de n8n (Asegúrate de que el workflow esté activo o en modo test)
url = "http://localhost:5678/webhook-test/agente-amenazas"

# Payload simulado con una IP maliciosa (Lista Negra)
payload = {
    "ip": "185.220.101.1"
}

print("Enviando alerta al Agente de IA...")

try:
    # Realizamos la petición POST al Webhook de n8n
    respuesta = requests.post(url, json=payload)
    
    # Verificamos si la petición fue exitosa (Status 200)
    if respuesta.status_code == 200:
        print(f"Status: {respuesta.status_code} - Éxito\n")
        print("Respuesta del Agente (JSON):")
        # Imprimimos la respuesta formateada
        print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))
    else:
        print(f"Error en la petición. Status: {respuesta.status_code}")
        print(respuesta.text)

except Exception as e:
    print(f"Error crítico de conexión: {e}")