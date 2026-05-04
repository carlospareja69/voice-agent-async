import asyncio

async def listen_microphone():
    while True:
        await asyncio.sleep(1)
        print("🎤 Escuchando...")
        yield "hola"

async def speech_to_text(audio):
    await asyncio.sleep(0.5)
    return audio

async def call_llm(text):
    await asyncio.sleep(1)
    return f"Respuesta a: {text}"

async def text_to_speech(text):
    await asyncio.sleep(0.5)
    print(f"🔊 {text}")

async def run_pipeline():
    async for audio in listen_microphone():
        text = await speech_to_text(audio)
        response = await call_llm(text)
        await text_to_speech(response)