# function for send request to the adapter
import requests
import json
import openai
def call_llm(model, prompt, api_key, api_url, max_tokens=16348):
    """
    Sends a request to the specified LLM adapter with the given model, prompt, API key, and API URL.

    Args:
        model (str): The name of the model to use.
        prompt (str): The input prompt to send to the model.
        api_key (str): The API key for authentication.
        api_url (str): The URL of the LLM adapter API.

    Returns:
        dict: The response from the LLM adapter.
    """
    import requests

    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        'messages': [{"role": "user", "content": prompt}],
        'model': model,
        'max_tokens': max_tokens

    }

    response = requests.post(api_url, headers=headers, json=payload)

    if response.status_code == 200:
        data = response.json()
        return data["choices"][0]["message"]["content"]
    else:
        response.raise_for_status()
 

    