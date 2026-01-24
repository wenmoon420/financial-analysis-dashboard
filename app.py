"""
AstroGlow Beauty App
A personalized beauty application combining astrology and color analysis
for customized skincare, makeup, wellness, and wardrobe recommendations.
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import json

# Import modules (will be created)
from astrology_data import get_zodiac_sign, ZODIAC_DATA
from color_analysis import COLOR_SEASONS, get_color_recommendations

# Page configuration
st.set_page_config(
    page_title="AstroGlow - Personalized Beauty & Wellness",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #ff6ec4, #7873f5, #4facfe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        text-align: center;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #7873f5;
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .info-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 1rem;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .recommendation-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #7873f5;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .color-box {
        width: 100%;
        height: 60px;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
    }
    .stButton>button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 0.5rem;
        padding: 0.5rem 2rem;
        font-weight: 600;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #764ba2 0%, #667eea 100%);
        border: none;
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables."""
    if 'user_profile' not in st.session_state:
        st.session_state.user_profile = {
            'name': '',
            'birth_date': None,
            'zodiac_sign': '',
            'color_season': '',
            'skin_type': '',
            'preferences': []
        }


def show_welcome():
    """Display welcome screen if user hasn't set up profile."""
    st.markdown('<div class="main-header">✨ Welcome to AstroGlow ✨</div>', unsafe_allow_html=True)

    st.markdown("""
        <div style="text-align: center; font-size: 1.2rem; color: #555; margin-bottom: 2rem;">
        Your personalized beauty companion powered by astrology and color science
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("### 🌟 Get Started")
        st.markdown("Create your personalized beauty profile to receive customized recommendations for:")
        st.markdown("- 💄 Makeup and color palettes")
        st.markdown("- 🧴 Skincare routines based on your zodiac")
        st.markdown("- 👗 Wardrobe colors that complement you")
        st.markdown("- 🧘 Wellness practices aligned with your sign")

        if st.button("Create Your Profile →", key="create_profile"):
            st.session_state.show_profile_setup = True
            st.rerun()


def profile_setup():
    """Handle user profile creation."""
    st.markdown('<div class="main-header">✨ Create Your Beauty Profile ✨</div>', unsafe_allow_html=True)

    with st.form("profile_form"):
        st.markdown("### Personal Information")

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Name", placeholder="Enter your name")
            birth_date = st.date_input(
                "Birth Date",
                min_value=datetime(1940, 1, 1),
                max_value=datetime.now(),
                value=datetime(1990, 1, 1)
            )

        with col2:
            skin_type = st.selectbox(
                "Skin Type",
                ["Dry", "Oily", "Combination", "Normal", "Sensitive"]
            )

            color_season = st.selectbox(
                "Color Season (if known)",
                ["Not sure", "Spring", "Summer", "Autumn", "Winter"],
                help="We'll help you discover your season if you're not sure!"
            )

        st.markdown("### Beauty Interests")
        preferences = st.multiselect(
            "What are you most interested in?",
            ["Skincare", "Makeup", "Haircare", "Wellness", "Fashion", "Fragrance"],
            default=["Skincare", "Makeup"]
        )

        submitted = st.form_submit_button("Save Profile ✨")

        if submitted:
            if name and birth_date:
                zodiac_sign = get_zodiac_sign(birth_date.month, birth_date.day)

                st.session_state.user_profile = {
                    'name': name,
                    'birth_date': birth_date,
                    'zodiac_sign': zodiac_sign,
                    'color_season': color_season if color_season != "Not sure" else "",
                    'skin_type': skin_type,
                    'preferences': preferences
                }
                st.session_state.profile_complete = True
                st.success(f"Welcome, {name}! Your profile has been created. ✨")
                st.rerun()
            else:
                st.error("Please fill in all required fields.")


def show_dashboard():
    """Display main dashboard with personalized recommendations."""
    profile = st.session_state.user_profile

    st.markdown(f'<div class="main-header">✨ Welcome Back, {profile["name"]}! ✨</div>', unsafe_allow_html=True)

    # User's zodiac info
    zodiac_data = ZODIAC_DATA[profile['zodiac_sign']]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
            <div class="info-card" style="background: linear-gradient(135deg, {zodiac_data['color']} 0%, {zodiac_data['secondary_color']} 100%);">
                <h2 style="margin:0;">{zodiac_data['symbol']} {profile['zodiac_sign']}</h2>
                <p style="margin:0.5rem 0;">Element: {zodiac_data['element']}</p>
                <p style="margin:0;">Ruling Planet: {zodiac_data['ruling_planet']}</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="info-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                <h2 style="margin:0;">🎨 Color Season</h2>
                <p style="margin:0.5rem 0; font-size: 1.5rem;">{profile['color_season'] or 'Not Set'}</p>
                <p style="margin:0;">Skin Type: {profile['skin_type']}</p>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
            <div class="info-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                <h2 style="margin:0;">💫 Today's Vibe</h2>
                <p style="margin:0.5rem 0;">{zodiac_data['today_focus']}</p>
                <p style="margin:0;">Energy: {zodiac_data['energy_type']}</p>
            </div>
        """, unsafe_allow_html=True)

    # Daily recommendations
    st.markdown('<div class="sub-header">🌟 Your Daily Beauty Ritual</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
            <div class="recommendation-card">
                <h3>🧴 Skincare Focus: {zodiac_data['skincare_focus']}</h3>
                <p>{zodiac_data['skincare_tip']}</p>
                <p><strong>Recommended ingredients:</strong> {', '.join(zodiac_data['key_ingredients'][:3])}</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="recommendation-card">
                <h3>💄 Makeup Mood: {zodiac_data['makeup_style']}</h3>
                <p>{zodiac_data['makeup_tip']}</p>
                <p><strong>Color of the day:</strong> {zodiac_data['power_color']}</p>
            </div>
        """, unsafe_allow_html=True)

    # Wellness recommendation
    st.markdown(f"""
        <div class="recommendation-card">
            <h3>🧘 Wellness Practice</h3>
            <p>{zodiac_data['wellness_practice']}</p>
        </div>
    """, unsafe_allow_html=True)

    # Quick tips
    st.markdown('<div class="sub-header">💡 Quick Tips Based on Your Sign</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(f"**Best time for skincare:** {zodiac_data['best_skincare_time']}")

    with col2:
        st.info(f"**Fragrance notes:** {', '.join(zodiac_data['fragrance_notes'])}")

    with col3:
        st.info(f"**Self-care ritual:** {zodiac_data['self_care_ritual']}")


def main():
    """Main application entry point."""
    initialize_session_state()

    # Sidebar navigation
    st.sidebar.markdown("## 🌙 Navigation")

    if st.session_state.get('profile_complete'):
        page = st.sidebar.radio(
            "Go to",
            ["🏠 Dashboard", "👤 My Profile", "🔮 Astrology Guide", "🎨 Color Analysis",
             "🧴 Skincare", "💄 Makeup", "👗 Wardrobe", "🧘 Wellness"]
        )

        if page == "🏠 Dashboard":
            show_dashboard()
        elif page == "👤 My Profile":
            profile_setup()
        else:
            st.info(f"Navigate to the {page} section using the pages in the sidebar!")
    else:
        if st.session_state.get('show_profile_setup'):
            profile_setup()
        else:
            show_welcome()

    # Sidebar info
    st.sidebar.markdown("---")
    st.sidebar.markdown("### ✨ About AstroGlow")
    st.sidebar.info(
        "Discover your unique beauty through the wisdom of astrology and "
        "the science of color analysis. Get personalized recommendations "
        "for skincare, makeup, wellness, and style."
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("*Made with ✨ and cosmic energy*")


if __name__ == "__main__":
    main()
