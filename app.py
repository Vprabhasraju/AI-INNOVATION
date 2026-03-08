import streamlit as st
import openai
import os

st.set_page_config(page_title="Brand Voice & Tweet Generator", page_icon="🐦", layout="centered")

st.title("🎯 Brand Voice & Tweet Generator")
st.markdown("Analyze a brand's voice and automatically generate 10 engaging tweets based on that voice.")

# PASTE YOUR OPENAI API KEY BELOW
api_key = "YOUR_API_KEY_HERE"
openai.api_key = api_key

with st.form("brand_form"):
    brand_name = st.text_input("Brand Name", placeholder="e.g., Nike")
    industry = st.text_input("Industry / Category", placeholder="e.g., Sportswear")
    campaign_objective = st.text_input("Campaign Objective", placeholder="e.g., Engagement")
    product_desc = st.text_area("Product Description", placeholder="e.g., Running shoes and athletic wear")
    
    submitted = st.form_submit_button("Generate Brand Voice & Tweets")

if submitted:
    if not brand_name or not industry:
        st.error("Brand Name and Industry are required!")
    else:
        with st.spinner("Analyzing Brand Voice..."):
            import time
            time.sleep(1.5) # Simulate API delay
            
            # Simulated Brand Voice
            brand_voice = f"""
            • **Brand tone:** Engaging, targeted, and highly relevant to {industry}.
            • **Target audience:** People interested in {brand_name} and the {industry} space.
            • **Content themes:** Highlighting the benefits of {product_desc} and driving {campaign_objective}.
            • **Communication style:** Clear, impactful, and conversational.
            """
            st.subheader("🎙️ Brand Voice Summary (Simulated)")
            st.info(brand_voice)

        with st.spinner("Generating 10 Tweets..."):
            time.sleep(2) # Simulate API delay
            
            # Simulated Tweets
            tweets = f"""
            1️⃣ Ready to level up your {industry} game? Discover what {brand_name} can do for you today! ✨ #{brand_name.replace(' ', '')} #Innovation

            2️⃣ Don't just dream about success, make it happen with {brand_name}. Your journey to better starts here. 🚀 #Motivation #Success

            3️⃣ We believe in delivering exactly what you need. Experience the best in {industry} with {product_desc}. 💯 #Quality

            4️⃣ Did you know? {brand_name} is designed to make your life easier and your goals more achievable. Let's grow together! 🌱 #DidYouKnow #Growth

            5️⃣ Your support means the world to us! Thank you for choosing {brand_name} as your trusted partner in {industry}. ❤️ #Community #Grateful

            6️⃣ Big things are happening at {brand_name}! Keep an eye out for exciting updates coming your way soon. 👀 #SneakPeek #Updates

            7️⃣ Why settle for less when you can have the best? Elevate your {industry} experience with us today. 🏆 #Excellence #TopTier

            8️⃣ Join the movement. Follow {brand_name} for the latest tips, tricks, and insights in the world of {industry}. 📈 #Insights #JoinUs

            9️⃣ It's more than just {product_desc} – it's a lifestyle. Embrace the change with {brand_name}. 🌟 #Lifestyle #Transformation

            🔟 We love seeing how you use {brand_name}! Tag us in your posts and let's spread the {industry} love together. 📸 #UserLove #FeatureFriday
            """
            
            st.subheader("🐦 Generated Tweets (Simulated)")
            st.success(tweets)
            
            st.warning("Note: These are simulated tweets. To get AI-customized tweets, you'll need to plug in a real OpenAI API key into the code.")
