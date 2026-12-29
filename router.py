import httpx 

from gemini_client import geminiCall 
from groq_client import groqCall 

def ask(prompt) :
    try :
        # caling gemini api
        output, tokens_used = geminiCall(prompt)

        print("Gemini Output:", output)
        print("Gemini Tokens Used:", tokens_used)  

        return output, tokens_used, "gemini"
    except httpx.HTTPError as e :
        # error declration
        print("Gemini API call failed.")
        print("Gemini Error:",e)

        # call groq api if gemini fails
        groq_output, groq_tokens_used = groqCall(prompt)

        print("Groq Output:", groq_output)
        print("Groq Tokens Used:", groq_tokens_used) 
        return groq_output, groq_tokens_used, "groq" 
