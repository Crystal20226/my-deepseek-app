import os
from pathlib import Path
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# 1. 页面配置（必须是第一个 Streamlit 命令）
st.set_page_config(page_title="DeepSeek 聊天室", page_icon="🤖")

# 2. 加载环境变量（只加载一次）
@st.cache_resource
def get_client():
    script_dir = Path(__file__).parent
    load_dotenv(dotenv_path=script_dir / '.env')
    return OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com"
    )

client = get_client()

# 3. 初始化聊天记录（存到 session_state 里，保证切换页面不丢失）
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

# 4. 显示标题
st.title("💬 DeepSeek 助手")

# 5. 显示历史聊天记录
for message in st.session_state.messages:
    # 不显示 system 消息，只显示 user 和 assistant
    if message["role"] == "system":
        continue
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. 接收用户输入（聊天输入框）
if prompt := st.chat_input("请输入你的问题..."):
    # 把用户输入添加到历史记录并显示
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 调用 DeepSeek API
    with st.chat_message("assistant"):
        # 显示一个转圈圈的加载状态
        with st.spinner("正在思考..."):
            response = client.chat.completions.create(
                model="deepseek-v4-pro",
                messages=st.session_state.messages,
                stream=False
            )
            reply = response.choices[0].message.content
            st.markdown(reply)
    
    # 把 AI 的回复也存进历史记录
    st.session_state.messages.append({"role": "assistant", "content": reply})