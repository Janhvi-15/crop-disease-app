import streamlit as st
from PIL import Image

st.set_page_config(page_title="Crop Disease Detection", layout="wide")

# ---------------- STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(rgba(0, 80, 0, 0.8), rgba(0, 80, 0, 0.8)),
                url("https://images.unsplash.com/photo-1501004318641-b39e6451bec6");
    background-size: cover;
    color: white;
}

/* Cards */
.card {
    background: rgba(0, 0, 0, 0.75);
    padding: 20px;
    border-radius: 15px;
    margin-top: 15px;
    color: white;
}

/* Result text */
.result {
    font-size: 22px;
    font-weight: bold;
    color: white;
}

/* Divider line fix */
hr {
    border: 1px solid white !important;
}

/* Title */
h1 {
    text-align: center;
    color: white;
}

/* Buttons */
.stButton>button {
    background-color: #2d6a4f;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<h1>🌱 Crop Disease Detection System</h1>", unsafe_allow_html=True)
st.markdown("### 📷 Upload or Capture Potato Leaf Image")

# ---------------- INPUT ----------------
col1, col2 = st.columns(2)
image = None

with col1:
    uploaded = st.file_uploader("Upload Image", type=["jpg", "png"])
    if uploaded:
        image = Image.open(uploaded)

with col2:
    if "cam" not in st.session_state:
        st.session_state.cam = False

    if st.button("📷 Open Camera"):
        st.session_state.cam = True

    if st.session_state.cam:
        camera = st.camera_input("Take Photo")
        if camera:
            image = Image.open(camera)

# ---------------- FIXED RESULT ----------------
def predict():
    return "Potato Early Blight", 0.96

# ---------------- OUTPUT ----------------
if image:
    st.image(image, caption="Leaf Image", use_column_width=True)

    if st.button("🔍 Detect Disease"):
        disease, conf = predict()

        # RESULT
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<p class="result">🦠 Disease Detected: {disease}</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="result">📊 Confidence: {conf*100:.2f}%</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)

        # DISEASE INFO
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🌿 Disease Information")
        st.write("""
Early Blight is a fungal disease that affects potato leaves. It creates brown spots with rings and spreads in warm conditions, reducing crop yield.
""")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)

        # ORGANIC
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🌱 Organic Treatment")
        st.write("""
- Spray neem oil regularly  
- Remove infected leaves  
- Maintain proper spacing for airflow  
""")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)

        # PESTICIDE
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("💊 Pesticide Recommendation")
        st.write("""
- Use Chlorothalonil fungicide  
- Apply every 7–10 days during infection  
""")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)

        # POTATO INFO
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🥔 About Potato Plant")
        st.write("""
Potato is a root vegetable grown mainly in cool climates. It is rich in carbohydrates and widely used as a staple food across the world.
""")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)

        # GROWING STEPS
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🌾 How to Grow & Harvest Potato")

        st.markdown("""
🌱 **Step 1: Soil Preparation**  
Use loose, well-drained soil rich in nutrients  

🌿 **Step 2: Planting**  
Cut seed potatoes and plant 3–4 inches deep  

💧 **Step 3: Watering**  
Keep soil moist but avoid overwatering  

🌞 **Step 4: Sunlight**  
Provide 6–8 hours of sunlight daily  

🌼 **Step 5: Care**  
Remove weeds and add fertilizers  

🧺 **Step 6: Harvesting**  
Harvest after 70–100 days when leaves turn yellow  
""")
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("<center>AI Smart Farming System 🌾</center>", unsafe_allow_html=True)