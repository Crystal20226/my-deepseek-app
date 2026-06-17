import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# 1. 获取当前脚本所在目录，并加载同目录下的 .env 文件
script_dir = Path(__file__).parent
env_path = script_dir / '.env'
load_dotenv(dotenv_path=env_path)

# 2. 从环境变量读取 API Key
api_key = os.environ.get('DEEPSEEK_API_KEY')

# 3. 创建客户端
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

# 4. 发送请求
response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello"}
    ],
    stream=False,
    # 如果你想要启用思考模式，可以把下面两行的注释去掉
    # reasoning_effort="high",
    # extra_body={"thinking": {"type": "enabled"}}
)

# 5. 打印回复
print(response.choices[0].message.content)