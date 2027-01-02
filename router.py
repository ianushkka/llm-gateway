import httpx 
import os 

from providers import call_provider

def ask(prompt) :

    provider_names = os.getenv("ACTIVE_PROVIDERS").split(",")

    for name in provider_names :
        try :
            output, tokens_used = call_provider(name.strip(), prompt)

            print(f"{name.capitalize()} Output:", output)
            print(f"{name.capitalize()} Tokens Used:", tokens_used)  

            return output, tokens_used, name.strip()        

        except httpx.HTTPError as e :
            print(f"{name.capitalize()} API call failed.")
            print(f"{name.capitalize()} Error:", e)

    raise RuntimeError("All providers failed")
