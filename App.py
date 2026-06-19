import streamlit as st

# ─────────────────────────────────────────────
# 頁面基本設定
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="專案開發紀錄 | AI 動態繪本生成器",
    page_icon="🚀",
    layout="centered", # 使用置中排版，閱讀體驗最像簡報
    initial_sidebar_state="collapsed"
)

# 自訂簡單乾淨的 CSS
st.markdown("""
<style>
    .report-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        border-left: 5px solid #6c63ff;
        color: #333333;
    }
    .report-card h4 { color: #6c63ff; margin-top: 0; }
    .tech-badge {
        background-color: #e9ecef;
        padding: 5px 15px;
        border-radius: 15px;
        font-weight: bold;
        color: #495057;
        margin-right: 10px;
        display: inline-block;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 標題與團隊資訊
# ─────────────────────────────────────────────
st.title("🚀 智慧學習：打造兒童專屬 AI 繪本故事")
st.markdown("#### 專案開發與實作紀錄展示")
st.markdown("**參賽成員：** 陳彥廷 ｜ **指導老師：** 徐明龍 博士")
st.divider()

# ─────────────────────────────────────────────
# 區塊 1：專案起源
# ─────────────────────────────────────────────
st.header("💡 1. 專案起源與企劃")
st.markdown("""
目前的數位學習工具缺乏高度的客製化與沉浸感，難以長時間吸引幼童的注意力。
本專案旨在解決此痛點，透過整合最新的生成式 AI 技術，打造一個**「無須註冊、無次數限制」**的動態繪本生成器，讓每位兒童都能擁有獨一無二的專屬故事與視覺體驗。
""")

# ─────────────────────────────────────────────
# 區塊 2：開發時間軸 (Timeline)
# ─────────────────────────────────────────────
st.header("⏳ 2. 系統開發與實作歷程")

st.markdown("""
<div class="report-card">
    <h4>階段一：發想與企劃</h4>
    <p>確立「智慧學習」主題，分析兒童閱讀痛點，並完成初期專案企畫書之撰寫。</p>
</div>
<div class="report-card">
    <h4>階段二：AI 協作程式開發</h4>
    <p>採用最新的 AI 輔助開發模式，交叉使用 <b>Gemini</b> 與 <b>Claude</b> 來進行 Python (Streamlit) 程式的架構設計與核心功能撰寫。</p>
</div>
<div class="report-card">
    <h4>階段三：版本控制與備份</h4>
    <p>將開發完成的程式碼導入 <b>GitHub</b>，進行嚴謹的版本控制，確保程式碼的穩定性與可追溯性。</p>
</div>
<div class="report-card">
    <h4>階段四：雲端部署架設</h4>
    <p>使用 <b>Render</b> 雲端平台連結 GitHub 儲存庫，採用 CI/CD 流程成功架設免付費的動態網站，實現隨點即用的目標。</p>
</div>
<div class="report-card">
    <h4>階段五：除錯與架構升級 (瓶頸突破)</h4>
    <p>初期遭遇故事及插圖生成不穩定的問題，團隊持續與 Gemini 進行深度溝通除錯。最終決定全面升級，導入更先進的 AI 模型，建構出完整的<b>多模態架構 (Multi-modal)</b>。</p>
</div>
<div class="report-card">
    <h4>階段六：最終成品誕生</h4>
    <p>成功整合文字、圖像與語音三大 AI 引擎，完成流暢的「AI 動態繪本生成器」，並具備 HTML 一鍵匯出保存功能。</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 區塊 3：核心技術架構
# ─────────────────────────────────────────────
st.header("⚙️ 3. 核心 AI 技術架構 (多模態整合)")
st.write("本系統並非依賴單一模型，而是巧妙串接三種不同領域的頂尖 AI 服務：")

col1, col2, col3 = st.columns(3)
with col1:
    st.info("**📝 文字與分鏡引擎**\n\n**Meta LLaMA 3.3 (70B)**\n\n透過 Groq API 提供極速的文字生成，負責撰寫具教育意義的故事，並擔任「分鏡導演」自動生成繪圖提示詞。")
with col2:
    st.success("**🎨 動態插圖引擎**\n\n**FLUX**\n\n透過 Pollinations.ai 串接，將 LLaMA 產出的分鏡提示詞，轉化為風格統一（如水彩、粉彩）的精美兒童繪本插圖。")
with col3:
    st.warning("**🔊 語音朗讀引擎**\n\n**Google TTS (gTTS)**\n\n使用 Google 先進的語音合成技術，將文字即時轉換為有聲導讀，並支援前端自由調整語速功能。")

st.divider()

# ─────────────────────────────────────────────
# 結語
# ─────────────────────────────────────────────
st.markdown("<h3 style='text-align: center;'>✨ 感謝委員評閱 ✨</h3>", unsafe_allow_html=True)
st.caption("本展示網頁採用 Python Streamlit 開發，部署於 Render 雲端平台。")
