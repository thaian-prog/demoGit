import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# --- CẤU HÌNH NĂNG LỰC SỐ & GIAO DIỆN ---
st.set_page_config(page_title="Đại sứ Di sản số", layout="centered")

# Thiết kế theo tông màu Vịnh Hạ Long (Xanh biển) và Nắng vàng Di sản [cite: 17, 3313]
st.markdown("""
    <style>
    .stApp { background-color: #F0F8FF; }
    .stButton>button { 
        background-color: #D4AF37; color: white; border-radius: 12px; 
        font-weight: bold; border: 2px solid #005B96;
    }
    .heritage-card { 
        background-color: white; padding: 20px; border-radius: 15px; 
        border-left: 8px solid #005B96; box-shadow: 5px 5px 15px rgba(0,0,0,0.1);
    }
    h1, h2 { color: #005B96; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

# --- KHỞI TẠO AI & RAG LOGIC ---
genai.configure(api_key="YOUR_GEMINI_API_KEY")
model = genai.GenerativeModel('gemini-1.5-flash')

def get_rag_context():
    # Trong thực tế, hàm này sẽ tìm kiếm trong file PDF GDĐP 
    return "Sách GDĐP Quảng Ninh ghi nhận 5 di tích quốc gia đặc biệt: Yên Tử, Bạch Đằng, Nhà Trần Đông Triều, Vịnh Hạ Long và Đền Cửa Ông."

# --- GIAO DIỆN CHÍNH ---
st.markdown("<h1>🏯 ĐẠI SỨ DI SẢN SỐ QUẢNG NINH</h1>", unsafe_allow_html=True)
st.caption("Công cụ phát triển Năng lực số 5.2.NC1b và 3.1.NC1a cho học sinh THPT [cite: 1722, 1785]")

tab1, tab2 = st.tabs(["📸 Nhận diện & Kể chuyện", "💬 Hỏi đáp Xuyên không"])

with tab1:
    uploaded_file = st.file_uploader("Quét ảnh Di sản/Món ăn đặc sản...", type=["jpg", "jpeg", "png"])
    
    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, use_column_width=True, caption="Di sản thực địa")
        
        if st.button("🎙️ Gặp Cố vấn Di sản"):
            with st.spinner("Đang truy xuất Sách GDĐP..."):
                prompt = f"""
                Bạn là 'Cố vấn Di sản'. Dựa trên ảnh và kiến thức từ: {get_rag_context()}.
                1. Nhận diện chính xác địa danh/món ăn (Ví dụ: Chùa Đồng [cite: 3722], Chả mực [cite: 6458]).
                2. Kể một câu chuyện 200 chữ hào hùng, dùng ngôn ngữ Gen Z.
                3. Trích dẫn đúng mốc lịch sử (Ví dụ: Lễ hội Tiên Công có từ thế kỷ XVII [cite: 3396]).
                """
                response = model.generate_content([prompt, img])
                st.markdown(f"<div class='heritage-card'>{response.text}</div>", unsafe_allow_html=True)

        if st.button("🚀 Cửa sổ Xuyên không"):
            with st.spinner("Kích hoạt cỗ máy thời gian..."):
                # Mô tả chi tiết âm thanh, màu sắc, trang phục theo yêu cầu [cite: 5231, 3724]
                travel_prompt = "Mô tả bối cảnh lịch sử của địa danh này tại Quảng Ninh (âm thanh trận chiến/chuông chùa, trang phục thời Trần/Lê, màu sắc rêu phong). Tạo Image Prompt tiếng Anh."
                res = model.generate_content([travel_prompt, img])
                st.info("✨ Vibe lịch sử đang hiện ra...")
                st.write(res.text)

with tab2:
    st.subheader("Hỏi đáp từ Sách Giáo dục địa phương")
    query = st.text_input("Đại sứ muốn biết thêm gì về Quảng Ninh?")
    if query:
        # Tích hợp chỉ báo 1.1.NC1b: Áp dụng kỹ thuật tìm kiếm [cite: 1670]
        res_chat = model.generate_content(f"Dựa trên tài liệu GDĐP Quảng Ninh, trả lời: {query}")
        st.chat_message("assistant").write(res_chat.text)

# --- CHỨC NĂNG XUẤT THẺ ĐẠI SỨ ---
st.divider()
if st.button("✨ XUẤT THẺ ĐẠI SỨ DI SẢN"):
    st.balloons()
    st.success("Đã tạo Thẻ Đại sứ kỹ thuật số thành công!")
    st.markdown("""
        **Năng lực số đạt được:**
        * **1.1.NC1b:** Áp dụng kỹ thuật tìm kiếm lấy dữ liệu di sản[cite: 1670].
        * **3.1.NC1a:** Sáng tạo nội dung số giới thiệu quê hương[cite: 1698].
    """)
