from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai import APIClient
from ibm_watsonx_ai.foundation_models import Model, ModelInference
from ibm_watsonx_ai.foundation_models.schema import TextChatParameters
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Set up the API key and project ID for IBM Watson 
apikey = os.getenv("watsonx_API")
project_id = os.getenv("project_id")

# Generation parameters
params = TextChatParameters(
    temperature=0.7,
    max_tokens=1024
)

model = ModelInference(
    model_id='meta-llama/llama-3-2-11b-vision-instruct', 
    params=params,
    credentials={
        "apikey": apikey,
        "url": "https://us-south.ml.cloud.ibm.com"
    },
    project_id=project_id
    )

q = "How to be happy?"
messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": q
                },
            ]
        }
    ]

generated_response = model.chat(messages=messages)
print(generated_response['choices'][0]['message']['content'])
