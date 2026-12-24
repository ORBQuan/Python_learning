from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL")
)

with open(".gitignore", "r", encoding="utf-8") as file:
    text = file.read()

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "system",
            "content": "你是一个擅长分析和总结文档的助手。"
        },
        {
            "role": "user",
            "content": f"""
                        请分析下面的文档，并进行总结。

                        要求：
                        1. 概括文档的核心内容
                        2. 提取重要知识点
                        3. 总结文档的结构
                        4. 如果有关键结论，请单独列出

                        文档内容：

                        {text}
                        """
        }
    ],
    max_tokens=2048
)

print(response.choices[0].message.content)