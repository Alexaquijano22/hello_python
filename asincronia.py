import asyncio;
import time;

async def pedir_cafe():
    print("Pidiendo café...") 
    time.sleep(2)
    print("Café listo!")
    return "Café"