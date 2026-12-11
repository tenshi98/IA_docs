import openai
openai.api_key = 'Coloca tu Clave'

def pregunta_gpt(prompt):
    respuesta = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=2048,
        n=1
    )
    respuesta2 = respuesta.choices[0].text.strip()
    return respuesta2

while True:
    prompt = input("¿Qué deseas preguntar a ChatGPT?")
    if prompt.lower() == "bye":
        break
    respuesta2 = pregunta_gpt(prompt)
    print(f"Respuesta: {respuesta2}")