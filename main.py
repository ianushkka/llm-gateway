import httpx 

from step1 import geminiCall 
from step2 import groqCall 

prompt = "Say Hi"

try :
    # caling gemini api
    output, tokens_used = geminiCall(prompt)

    print("Gemini Output:", output)
    print("Gemini Tokens Used:", tokens_used)  

except httpx.HTTPError as e :
    # error declration
    print("Gemini API call failed.")
    print("Gemini Error:",e)

    # call groq api if gemini fails
    groq_output, groq_tokens_used = groqCall(prompt)

    print("Groq Output:", groq_output)
    print("Groq Tokens Used:", groq_tokens_used)  
