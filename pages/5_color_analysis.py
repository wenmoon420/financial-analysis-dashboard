"""
Color analysis quiz to determine your seasonal color type.
"""

import streamlit as st
from color_analysis import COLOR_SEASONS, determine_season_quiz, calculate_season_score

st.set_page_config(page_title="Color Analysis - AstroGlow", page_icon="🎨", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .color-header {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(90deg, #ffd3b6, #ffaaa5, #ff8b94);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .season-result {
        background: linear-gradient(135deg, #ffd3b6 0%, #ffaaa5 100%);
        padding: 2rem;
        border-radius: 1rem;
        color: #333;
        margin: 2rem 0;
        text-align: center;
    }
    .season-description {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #ff8b94;
    }
    .color-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
        gap: 1rem;
        margin: 1rem 0;
    }
    .color-box-large {
        height: 100px;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)


def initialize_quiz_state():
    """Initialize quiz session state."""
    if 'quiz_started' not in st.session_state:
        st.session_state.quiz_started = False
    if 'quiz_answers' not in st.session_state:
        st.session_state.quiz_answers = []
    if 'quiz_completed' not in st.session_state:
        st.session_state.quiz_completed = False
    if 'determined_season' not in st.session_state:
        st.session_state.determined_season = None


def show_season_info(season):
    """Display comprehensive information about a color season."""
    season_data = COLOR_SEASONS[season]

    st.markdown(f"""
        <div class="season-result">
            <h2>You are a {season}!</h2>
            <p style="font-size: 1.2rem; margin-top: 1rem;">{season_data['description']}</p>
        </div>
    """, unsafe_allow_html=True)

    # Characteristics
    st.markdown("### Your Color Profile")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
            <div class="season-description">
                <h4>🎨 Undertone</h4>
                <p>{season_data['undertone']}</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            <div class="season-description">
                <h4>👤 Typical Characteristics</h4>
                <p><strong>Skin:</strong> {season_data['characteristics']['skin']}</p>
                <p><strong>Hair:</strong> {season_data['characteristics']['hair']}</p>
                <p><strong>Eyes:</strong> {season_data['characteristics']['eyes']}</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="season-description">
                <h4>✨ Overall Vibe</h4>
                <p>{season_data['characteristics']['overall']}</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            <div class="season-description">
                <h4>💍 Best Metals</h4>
                <p>{', '.join(season_data['metals'])}</p>
            </div>
        """, unsafe_allow_html=True)

    # Color palette
    st.markdown("### 🎨 Your Color Palette")

    st.markdown("#### Colors That Make You Shine")
    st.markdown('<div class="color-grid">', unsafe_allow_html=True)

    cols = st.columns(5)
    for i, color in enumerate(season_data['best_colors'][:10]):
        with cols[i % 5]:
            st.markdown(f'<div class="color-box-large" style="background-color: {color};"></div>',
                       unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Makeup colors
    st.markdown("### 💄 Your Makeup Palette")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**Blush Shades:**")
        for blush in season_data['blush']:
            st.markdown(f"- {blush}")

    with col2:
        st.markdown("**Lipstick Colors:**")
        for lip in season_data['lipstick'][:4]:
            st.markdown(f"- {lip}")

    with col3:
        st.markdown("**Eyeshadow:**")
        for shadow in season_data['eyeshadow'][:4]:
            st.markdown(f"- {shadow}")

    # Wardrobe
    st.markdown("### 👗 Your Wardrobe Colors")

    col1, col2 = st.columns(2)

    with col1:
        st.success("**Neutrals (Build your wardrobe around these):**\n" +
                   "\n".join([f"- {neutral}" for neutral in season_data['neutrals']]))

    with col2:
        st.success("**Accent Colors:**\n" +
                   "\n".join([f"- {accent}" for accent in season_data['accent_colors']]))

    # Style tips
    st.markdown("### 💡 Style Tips for " + season)

    for tip in season_data['style_tips']:
        st.info(f"✨ {tip}")

    # Save to profile
    if st.button("Save " + season + " to My Profile", type="primary"):
        if st.session_state.get('profile_complete'):
            st.session_state.user_profile['color_season'] = season
            st.success(f"✨ {season} saved to your profile!")
            st.balloons()
        else:
            st.warning("Please create your profile first!")


def main():
    st.markdown('<div class="color-header">🎨 Discover Your Color Season</div>', unsafe_allow_html=True)

    initialize_quiz_state()

    # Introduction
    if not st.session_state.quiz_started and not st.session_state.quiz_completed:
        st.markdown("""
            ### Welcome to Your Color Analysis Journey!

            Discover which of the four seasonal color types best suits you. Your color season is based on:
            - Your skin's undertone (warm or cool)
            - The level of contrast in your natural coloring
            - How different colors make you look

            The four seasons are:
        """)

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown("""
                **🌸 Spring**
                Warm, bright, and clear
            """)

        with col2:
            st.markdown("""
                **☀️ Summer**
                Cool, soft, and muted
            """)

        with col3:
            st.markdown("""
                **🍂 Autumn**
                Warm, rich, and earthy
            """)

        with col4:
            st.markdown("""
                **❄️ Winter**
                Cool, clear, and contrasting
            """)

        st.markdown("---")

        col1, col2, col3 = st.columns([1, 1, 1])

        with col2:
            if st.button("Start Color Analysis Quiz", type="primary", use_container_width=True):
                st.session_state.quiz_started = True
                st.session_state.quiz_answers = []
                st.session_state.quiz_completed = False
                st.rerun()

        st.markdown("---")

        # Show all seasons info
        st.markdown("### Learn About Each Season")

        season_tabs = st.tabs(["🌸 Spring", "☀️ Summer", "🍂 Autumn", "❄️ Winter"])

        for i, (season_name, season_tab) in enumerate(zip(["Spring", "Summer", "Autumn", "Winter"], season_tabs)):
            with season_tab:
                show_season_info(season_name)

    # Quiz in progress
    elif st.session_state.quiz_started and not st.session_state.quiz_completed:
        st.markdown("### Answer These Questions About Your Natural Coloring")

        questions = determine_season_quiz()

        with st.form("color_quiz_form"):
            answers = []

            for i, q in enumerate(questions):
                st.markdown(f"#### Question {i + 1}: {q['question']}")
                answer = st.radio(
                    f"Select your answer:",
                    list(q['options'].keys()),
                    key=f"q_{i}"
                )
                answers.append(answer)

            submitted = st.form_submit_button("Get My Color Season!", type="primary")

            if submitted:
                st.session_state.quiz_answers = answers
                season = calculate_season_score(answers)
                st.session_state.determined_season = season
                st.session_state.quiz_completed = True
                st.session_state.quiz_started = False
                st.rerun()

    # Quiz completed
    elif st.session_state.quiz_completed and st.session_state.determined_season:
        season = st.session_state.determined_season

        show_season_info(season)

        st.markdown("---")

        col1, col2, col3 = st.columns([1, 1, 1])

        with col1:
            if st.button("Retake Quiz"):
                st.session_state.quiz_started = True
                st.session_state.quiz_answers = []
                st.session_state.quiz_completed = False
                st.session_state.determined_season = None
                st.rerun()

        with col2:
            if st.button("View All Seasons"):
                st.session_state.quiz_completed = False
                st.session_state.quiz_started = False
                st.rerun()

        with col3:
            if st.button("Go to Dashboard"):
                st.switch_page("app.py")

    # Additional resources
    st.markdown("---")

    with st.expander("📚 More About Color Analysis"):
        st.markdown("""
            ### The Science of Seasonal Color Analysis

            Seasonal color analysis is based on the theory that certain colors harmonize with
            your natural coloring (skin, hair, and eyes) better than others.

            **The Four Seasons:**

            - **Spring & Autumn** have warm undertones (golden, peachy)
            - **Summer & Winter** have cool undertones (pink, blue)

            - **Spring & Winter** have clear, bright coloring
            - **Summer & Autumn** have muted, soft coloring

            **How to Use Your Season:**

            1. **Build your wardrobe** around your neutral and best colors
            2. **Choose makeup** in your seasonal palette
            3. **Select jewelry** in your best metals
            4. **Experiment** within your season to find your favorites

            Remember: These are guidelines, not rules! The most important thing is
            wearing colors that make you feel confident and beautiful.
        """)

    with st.expander("💡 Tips for Determining Your Season"):
        st.markdown("""
            ### Not sure of your answer? Try these tests:

            **The Jewelry Test:**
            - Hold gold and silver jewelry near your face in natural light
            - Which metal makes your skin look brighter and clearer?
            - Gold = Warm (Spring/Autumn), Silver = Cool (Summer/Winter)

            **The Vein Test:**
            - Look at the veins on your inner wrist
            - Green veins = Warm undertone
            - Blue/purple veins = Cool undertone

            **The White Test:**
            - Hold pure white and cream/ivory fabric near your face
            - Which one makes your skin look clearer?
            - Cream/ivory = Warm, Pure white = Cool

            **The Black Test:**
            - Does pure black make you look washed out? = Not Winter
            - Does black make you pop? = Likely Winter

            **The Sun Test:**
            - Do you tan easily? = Likely warm (Spring/Autumn)
            - Do you burn easily? = Likely cool (Summer/Winter)
        """)


if __name__ == "__main__":
    main()
