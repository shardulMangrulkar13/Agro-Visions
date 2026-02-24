import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import joblib

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="AgroVision 🌾 Crop Yield Predictor",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Load trained model
# -----------------------------
model = joblib.load("crop_model.pkl")

# -----------------------------
# Multilingual UI text
# -----------------------------
text = {
    "English": {
        "title":"🌾 AgroVision - Crop Yield Predictor",
        "input":"Input Parameters","predict":"Predict Yield",
        "rainfall":"Rainfall (mm)","area":"Area (ha)","crop":"Crop Type",
        "soil_n":"Soil N (%)","soil_p":"Soil P (%)","soil_k":"Soil K (%)","soil_ph":"Soil pH",
        "predicted":"Predicted Yield","recommend":"Recommendations",
        "dataset":"Crop Yield Dataset Visualizations","tips":"📘 Tips for Farmers",
        "tips_content": """
- 🌧️ **Rainfall (mm):** Too little = drought risk, too much = crop damage.  
- 🌾 **Area (ha):** Larger area usually increases total yield.  
- 🟢 **Soil N (Nitrogen %):** Helps in leaf growth. Low nitrogen = yellowish leaves.  
- 🟡 **Soil P (Phosphorus %):** Supports root development & flowering.  
- 🟤 **Soil K (Potassium %):** Strengthens plants & improves disease resistance.  
- ⚖️ **Soil pH:** Ideal range is 6.0 – 7.0. Outside this range, yield drops.  
- 📊 **Predicted Yield:** Shows estimated tonnes of crop you may harvest.  
- 💡 **Recommendations:** Optimize irrigation & fertilizer use.  
"""
    },
    "Hindi": {
        "title":"🌾 एग्रोविजन - फसल उत्पादन अनुमानक",
        "input":"इनपुट पैरामीटर","predict":"उत्पादन अनुमानित करें",
        "rainfall":"वर्षा (मिमी)","area":"क्षेत्रफल (हेक्टेयर)","crop":"फसल का प्रकार",
        "soil_n":"मृदा N (%)","soil_p":"मृदा P (%)","soil_k":"मृदा K (%)","soil_ph":"मृदा pH",
        "predicted":"अनुमानित उत्पादन","recommend":"सिफारिशें",
        "dataset":"फसल उत्पादन डेटा विज़ुअलाइज़ेशन","tips":"📘 किसानों के लिए सुझाव",
        "tips_content": """
- 🌧️ **वर्षा (मिमी):** बहुत कम = सूखे का खतरा, बहुत अधिक = फसल को नुकसान।  
- 🌾 **क्षेत्रफल (हेक्टेयर):** बड़ा क्षेत्र = ज्यादा उत्पादन।  
- 🟢 **मृदा N (नाइट्रोजन %):** पत्तियों की वृद्धि। कमी = पीली पत्तियाँ।  
- 🟡 **मृदा P (फॉस्फोरस %):** जड़ों और फूलों का विकास।  
- 🟤 **मृदा K (पोटैशियम %):** पौधों को मजबूत और रोग प्रतिरोधक क्षमता।  
- ⚖️ **मृदा pH:** आदर्श सीमा 6.0 – 7.0।  
- 📊 **अनुमानित उत्पादन:** आप कितने टन फसल प्राप्त कर सकते हैं।  
- 💡 **सिफारिशें:** सिंचाई और उर्वरक का सही उपयोग।  
"""
    },
    "Marathi": {
        "title":"🌾 अ‍ॅग्रोव्हिजन - पीक उत्पादन अंदाज",
        "input":"इनपुट पॅरामीटर्स","predict":"उत्पादन अंदाज",
        "rainfall":"पर्जन्य (मिमी)","area":"क्षेत्र (हेक्टेअर)","crop":"पीक प्रकार",
        "soil_n":"माती N (%)","soil_p":"माती P (%)","soil_k":"माती K (%)","soil_ph":"माती pH",
        "predicted":"अंदाजित उत्पादन","recommend":"शिफारसी",
        "dataset":"पीक उत्पादन डेटा व्हिज्युअलायझेशन","tips":"📘 शेतकऱ्यांसाठी टिप्स",
        "tips_content": """
- 🌧️ **पाऊस (मिमी):** खूप कमी = दुष्काळाचा धोका, खूप जास्त = नुकसान।  
- 🌾 **क्षेत्र (हेक्टेअर):** मोठे क्षेत्र = जास्त उत्पादन।  
- 🟢 **मातीतील N (नायट्रोजन %):** पानांची वाढ। कमी = पिवळी पाने।  
- 🟡 **मातीतील P (फॉस्फरस %):** मुळांची वाढ आणि फुलोरा।  
- 🟤 **मातीतील K (पोटॅशियम %):** झाडे मजबूत व रोगप्रतिरोधक।  
- ⚖️ **मातीचा pH:** 6.0 – 7.0 आदर्श।  
- 📊 **अंदाजित उत्पादन:** किती टन पीक मिळेल।  
- 💡 **शिफारसी:** सिंचन आणि खतांचा योग्य वापर।  
"""
    }
}

# -----------------------------
# Sidebar: Language selection
# -----------------------------
language = st.sidebar.selectbox("Select Language / भाषा / भाषा निवडा", ["English","Hindi","Marathi"])
t = text[language]

# -----------------------------
# Header
# -----------------------------
st.markdown(f"<h1 style='text-align: center; color: green;'>{t['title']} - Team AgroVision</h1>", unsafe_allow_html=True)
st.markdown("---")

# -----------------------------
# Sidebar inputs in form
# -----------------------------
with st.sidebar.form("predict_form"):
    st.header(t["input"])
    rainfall = st.slider(t["rainfall"], 500, 2500, 1200)
    area = st.slider(t["area"], 1, 500, 50)
    crop = st.selectbox(t["crop"], ["Wheat","Rice","Maize"])
    soil_n = st.slider(t["soil_n"], 0, 100, 50)
    soil_p = st.slider(t["soil_p"], 0, 100, 30)
    soil_k = st.slider(t["soil_k"], 0, 100, 40)
    soil_ph = st.slider(t["soil_ph"], 0.0, 14.0, 6.5)

    market_price = st.number_input("Market Price (₹ per tonne)", min_value=1000, value=2000)
    total_cost = st.number_input("Total Farming Cost (₹)", min_value=1000, value=50000)

    submitted = st.form_submit_button(t["predict"])

# -----------------------------
# Prediction & Recommendations
# -----------------------------
if submitted:
    df_input = pd.DataFrame({
        'Rainfall_mm':[rainfall],
        'Area_ha':[area],
        'Soil_N':[soil_n],
        'Soil_P':[soil_p],
        'Soil_K':[soil_k],
        'Soil_pH':[soil_ph],
        'Crop_Type_Maize':[1 if crop=="Maize" else 0],
        'Crop_Type_Rice':[1 if crop=="Rice" else 0],
        'Crop_Type_Wheat':[1 if crop=="Wheat" else 0]
    })
    
    pred = model.predict(df_input)[0]
    profit = (pred * market_price) - total_cost

    # Recommendations
    recs = []
    rec_map = {
        "irrigation": {"English":"💧 Increase irrigation","Hindi":"💧 सिंचाई बढ़ाएँ","Marathi":"💧 पाणीपुरवठा वाढवा"},
        "nitrogen": {"English":"🟢 Add Nitrogen fertilizer","Hindi":"🟢 नाइट्रोजन उर्वरक डालें","Marathi":"🟢 नायट्रोजन खत द्या"},
        "phosphorus":{"English":"🟡 Add Phosphorus fertilizer","Hindi":"🟡 फास्फोरस उर्वरक डालें","Marathi":"🟡 फॉस्फरस खत द्या"},
        "potassium":{"English":"🟤 Add Potassium fertilizer","Hindi":"🟤 पोटैशियम उर्वरक डालें","Marathi":"🟤 पोटॅशियम खत द्या"}
    }

    if pred < 50: recs.append(rec_map["irrigation"][language])
    if soil_n < 50: recs.append(rec_map["nitrogen"][language])
    if soil_p < 30: recs.append(rec_map["phosphorus"][language])
    if soil_k < 40: recs.append(rec_map["potassium"][language])

    st.metric(label=t["predicted"], value=f"{round(pred,2)} tonnes")

    if recs:
        st.subheader(t["recommend"])
        for r in recs:
            st.success(r)
    else:
        st.info("✅ Soil and irrigation levels are sufficient!")

    # Predicted vs Historical Yield Chart
    st.subheader("📊 Predicted vs Historical Yield")
    df_compare = pd.read_csv("data/india_crop_yield.csv").tail(10).copy()
    df_compare['Predicted_Yield'] = pred
    fig_bar = px.bar(
        df_compare,
        x='Crop_Type',
        y=['Production_tonnes', 'Predicted_Yield'],
        barmode='group',
        color_discrete_map={"Production_tonnes":"blue","Predicted_Yield":"green"},
        labels={"value":"Yield (tonnes)","variable":"Type"},
        title="Historical vs Predicted Yield"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# Dataset visualizations
# -----------------------------
st.subheader(t["dataset"])
df_data = pd.read_csv("data/india_crop_yield.csv")

plt.figure(figsize=(12,6))
sns.set_style("whitegrid")
sns.scatterplot(
    data=df_data,
    x="Rainfall_mm",
    y="Production_tonnes",
    hue="Crop_Type",
    palette="Set2",
    s=80,
    alpha=0.7,
    edgecolor="black"
)
plt.title("🌱 Rainfall vs Yield", fontsize=16)
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (tonnes)")
st.pyplot(plt)

fig = px.scatter(
    df_data,
    x="Rainfall_mm",
    y="Production_tonnes",
    color="Crop_Type",
    size="Area_ha",
    size_max=15,
    opacity=0.7,
    hover_data=["Soil_N","Soil_P","Soil_K","Soil_pH"],
    title="Interactive Rainfall vs Yield"
)
st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Tips Section
# -----------------------------
st.subheader(t["tips"])
st.info(t["tips_content"])
