import streamlit as st
import ollama

st.set_page_config(page_title="chottoGPT", layout="wide")

# ===== CSS =====
st.markdown("""
<style>
.stTextInput {
    position: fixed;
    bottom: 20px;
    left: 20%;
    width: 60%;
    z-index: 100;
}

.chat-container {
    padding-bottom: 120px;
}
</style>

<script>
function scrollToBottom() {
    var element = document.getElementById("bottom");
    if (element) {
        element.scrollIntoView({behavior: "smooth"});
    }
}
window.onload = scrollToBottom;
</script>
""", unsafe_allow_html=True)

# ===== ロゴ =====
st.image("logo.png", width=100)

# ===== タイトル =====
st.markdown(
    """
    <h2 style='text-align:center;'>chottoGPT</h2>
    <p style='text-align:center;color:gray;'>学生が作ったAI</p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ===== 履歴 =====
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """
日本語で自然に答えてください。
英語は基本的に使わないでください。
カタカナ表記を優先してください。
"""
        }
    ]

# ===== 表示 =====
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f"<div style='text-align:right; margin:10px;'><div style='display:inline-block;background:#007AFF;color:white;padding:10px;border-radius:15px;'>{msg['content']}</div></div>",
            unsafe_allow_html=True
        )
    elif msg["role"] == "assistant":
        st.markdown(
            f"<div style='text-align:left; margin:10px;'><div style='display:inline-block;background:#E5E5EA;padding:10px;border-radius:15px;'>{msg['content']}</div></div>",
            unsafe_allow_html=True
        )

st.markdown('<div id="bottom"></div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ===== 入力（1つだけ＋Enter送信）=====
user_input = st.text_input("メッセージを入力してEnter", key="input")

# ===== 送信処理 =====
if user_input and st.session_state.get("last_input") != user_input:
    # 前回入力を保存（←これが重要）
    st.session_state["last_input"] = user_input

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.spinner("高速思考中..."):
        response = ollama.chat(
            model="mistral",
            messages=st.session_state.messages,
            options={
                "temperature": 0.6,
                "num_predict": 100
            }
        )

    reply = response["message"]["content"]

    # ===== 軽い整形（英語減らす）=====
    reply = reply.replace("Mount Everest", "エベレスト")

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    st.rerun()