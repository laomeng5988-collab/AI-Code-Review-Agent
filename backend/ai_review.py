
import os
from openai import OpenAI

api_key = os.getenv("DEEPSEEK_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

def review_code(code):
    prompt = f"""
你现在是一个资深软件工程师。

请分析以下代码：

1. 代码功能
2. 潜在Bug
3. 性能问题
4. 安全问题
5. 优化建议
6. README说明

代码如下：

{code}
"""

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是代码审查专家"},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
