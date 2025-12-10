import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

# Cargar variables de entorno desde el archivo .env
load_dotenv()

try:
    # El cliente busca automáticamente la clave en la variable de entorno GEMINI_API_KEY
    client = genai.Client()
    print("Cliente de Gemini inicializado correctamente.")

except Exception as e:
    print(f"Error al inicializar el cliente: {e}")
    print("Asegúrate de que la variable GEMINI_API_KEY esté correctamente configurada.")
    exit()

MODEL_NAME = "gemini-2.5-flash"  # Modelo eficiente y apto para el nivel gratuito
while True:
    try:
        PROMPT = input("Pregunta a Gemini:")

    except EOFError:
        print("\n\nPulsado CTRL+D. Termina el programa.")
        break
    except KeyboardInterrupt:
        print("\n\nPulsado CTRL+C. Termina el programa.")
        break
    except Exception as e:
        print(f"\n\nOcurrió un error inesperado: {e}")
        break

    print(f"\n--- Generando respuesta con {MODEL_NAME} ---")
    print(f"Pregunta: {PROMPT}")

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=PROMPT,
        )

        print("\nRespuesta de Gemini:")
        print("-" * 30)
        print(response.text)
        print("-" * 30)

    except APIError as e:
        print(f"\n\nError de la API de Gemini: {e}")
        print("Esto podría deberse a que excediste el límite gratuito, clave incorrecta o problemas de red.")
    except Exception as e:
        print(f"\n\nOcurrió un error inesperado: {e}")
