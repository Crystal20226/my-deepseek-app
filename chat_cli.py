import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# 1. 加载环境变量
script_dir = Path(__file__).parent
load_dotenv(dotenv_path=script_dir / '.env')

# 2. 创建客户端
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com"
)

# 3. 初始化对话历史（系统提示词设定 AI 的角色）
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("🤖 DeepSeek 对话已启动！输入 'exit' 或 'quit' 退出。\n")

# 4. 进入循环对话
while True:
    # 获取用户输入
    user_input = input("👤 你: ")
    
    # 退出条件
    if user_input.lower() in ['exit', 'quit', '退出']:
        print("👋 再见！")
        break
    
    # 将用户消息加入历史
    messages.append({"role": "user", "content": user_input})
    
    # 调用 API（带上全部历史记录）
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=messages,
        stream=False
    )
    
    # 获取 AI 回复
    assistant_reply = response.choices[0].message.content
    print(f"🤖 AI: {assistant_reply}\n")
    
    # 将 AI 回复也加入历史，以便下一轮记住上下文
    messages.append({"role": "assistant", "content": assistant_reply})