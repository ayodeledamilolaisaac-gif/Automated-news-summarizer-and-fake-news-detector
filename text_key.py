import openai

print("API key ok!" if openai.api_key else "Key missing")
