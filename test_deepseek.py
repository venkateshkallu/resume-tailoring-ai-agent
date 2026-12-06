import os
from typing import Any, cast

from dotenv import load_dotenv
from litellm import completion

load_dotenv()

response = completion(
    model="deepseek/deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    messages=[
        {
            "role": "user",
            "content": "Reply with: DeepSeek connection successful"
        }
    ]
)

print(response.choices[0].message.content)