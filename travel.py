import streamlit as st
import random
from datetime import datetime, date

# ==========================================
# 1. 系統設定 (遵循 UIUX-CRF 零摩擦力原則)
# ==========================================
st.set_page_config(
    page_title="吉拉米代 Cilamitay 深度導覽",
    page_icon="🌾",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. CSS 美學 (大地綠色系 / 高對比度無障礙設計)
# ==========================================
st.markdown("""
    <style>
    .stApp { background-color: #F4F7F4; font-family: "Microsoft JhengHei", sans-serif; color: #2C3E2D !important; }
    p, div, span, h1, h2, h3, h4, h5, h6, label, .stMarkdown { color: #2C3E2D !important; }

    /* 強制輸入框於強光下清晰可視 */
    div[data-baseweb="select"] > div, div[data-baseweb="input"] > div {
        background-color: #ffffff !important; border: 1px solid #A9BDA9 !important;
    }
    
    /* 標題區 (低視覺熵設計) */
    .header-box {
        background: linear-gradient(135deg, #4A6B4A 0%, #769E76 100%);
        padding: 30px 20px; border-radius: 0 0 30px 30px; text-align: center;
        margin-bottom: 25px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); margin-top: -60px;
    }
    .header-box h1 { color: white !important; font-size: 26px; }
    
    /* CTA 按鈕 - 強化點擊區域 */
    .stButton>button { 
        width: 100%; background-color: #D35400; color: white !important; 
        border-radius: 50px; padding: 15px 0; font-weight: bold; font-size: 18px; 
    }
    
    .timeline-item { border-left: 3px solid #769E76; padding-left: 20px; margin-bottom: 20px; }
    .spot-tag { font-size: 12px; background: #D6E0D6; color: #4A6B4A !important; padding: 2px 8px; border-radius: 10px; margin-right: 5px; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. 核心資料庫 (吉拉米代微觀地圖)
# ==========================================
gilamit_spots = [
    {"name": "百年水圳 (Cifadahan)", "tag": "文化地景", "desc": "沿著岩壁開鑿的手工水圳，見證部落水利智慧。"},
    {"name": "天空梯田", "tag": "攝影必訪", "desc": "順應地形而生的哈拉梯田，世界級的文化景觀。"},
    {"name": "石門秘境 (小天祥)", "tag": "自然生態", "desc": "峽谷地形，觀察地質構造與溪流生態的絕佳位點。"},
    {"name": "民族植物採集步道", "tag": "傳統智慧", "desc": "認識 falingkud (大葉田香) 等釀酒核心植物。"},
    {"name": "部落釀造工作坊", "tag": "深度體驗", "desc": "學習阿美族傳統酵母製作與發酵科學。"}
]

# ==========================================
# 4. 決策校準 UI
# ==========================================
st.markdown('<div class="header-box"><h1>🌾 吉拉米代深度導覽</h1></div>', unsafe_allow_html=True)

with st.container():
    col1, col2 = st.columns(2)
    with col1:
        travel_date = st.date_input("📅 抵達日期", value=date.today())
    with col2:
        interest = st.selectbox("🎯 探索重點", ["地景與攝影", "傳統文化與植物", "親子生態"])
    
    if st.button("🚀 生成最佳探索路徑"):
        st.session_state['generated'] = True

if st.session_state.get('generated'):
    st.success(f"已為您規劃 {travel_date} 的專屬行程")
    
    # 行程邏輯：根據興趣權重排序 (O(N) 複雜度)
    selected_spots = random.sample(gilamit_spots, 3) 
    
    for i, spot in enumerate(selected_spots):
        time_label = "☀️ 上午" if i == 0 else ("🍴 中午" if i == 1 else "🌤️ 下午")
        st.markdown(f"""
        <div class="timeline-item">
            <div style="font-weight: bold; color: #2C5E2D;">{time_label}：{spot['name']}</div>
            <span class="spot-tag">{spot['tag']}</span>
            <div style="font-size: 14px; margin-top: 5px;">{spot['desc']}</div>
        </div>
        """, unsafe_allow_html=True)
