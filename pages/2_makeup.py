"""
Makeup recommendations page based on zodiac sign and color season.
"""

import streamlit as st
from astrology_data import ZODIAC_DATA
from color_analysis import COLOR_SEASONS

st.set_page_config(page_title="Makeup - AstroGlow", page_icon="💄", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .makeup-header {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(90deg, #ff6ec4, #7873f5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .color-palette {
        display: flex;
        gap: 0.5rem;
        margin: 1rem 0;
        flex-wrap: wrap;
    }
    .color-swatch {
        width: 80px;
        height: 80px;
        border-radius: 0.5rem;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 0.8rem;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    .makeup-look-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #ff6ec4;
    }
    .product-rec {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 0.5rem;
        color: white;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)


def get_makeup_look(zodiac_sign, color_season, look_type):
    """Generate specific makeup look."""
    zodiac_data = ZODIAC_DATA[zodiac_sign]
    season_data = COLOR_SEASONS.get(color_season, {}) if color_season else {}

    looks = {
        'everyday': {
            'name': 'Everyday Glow',
            'description': f'A fresh, natural look perfect for {zodiac_sign}\'s daily vibe',
        },
        'evening': {
            'name': 'Evening Glamour',
            'description': f'Turn up the drama with {zodiac_sign}\'s signature bold style',
        },
        'romantic': {
            'name': 'Romantic & Soft',
            'description': f'Soft and dreamy, perfect for special occasions',
        },
    }

    return looks.get(look_type, looks['everyday'])


def main():
    st.markdown('<div class="makeup-header">💄 Your Personalized Makeup Guide</div>', unsafe_allow_html=True)

    # Check if user has profile
    if not st.session_state.get('profile_complete'):
        st.warning("Please create your profile first to get personalized recommendations!")
        if st.button("Create Profile"):
            st.switch_page("app.py")
        return

    profile = st.session_state.user_profile
    zodiac_sign = profile['zodiac_sign']
    color_season = profile.get('color_season', '')

    zodiac_data = ZODIAC_DATA[zodiac_sign]
    season_data = COLOR_SEASONS.get(color_season, {}) if color_season else None

    # Header
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown(f"### {profile['name']}'s Cosmic Makeup Palette")
        st.write(f"**Zodiac:** {zodiac_data['symbol']} {zodiac_sign}")
        if color_season:
            st.write(f"**Color Season:** {color_season}")

    with col2:
        st.info(f"**Makeup Style:** {zodiac_data['makeup_style']}")

    st.markdown("---")

    # Makeup philosophy
    st.markdown(f"""
        <div class="makeup-look-card">
            <h3>✨ Your {zodiac_sign} Makeup Philosophy</h3>
            <p>{zodiac_data['makeup_tip']}</p>
            <p><strong>Signature Look:</strong> {zodiac_data['makeup_style']}</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Color palettes
    st.markdown("### 🎨 Your Power Colors")

    tab1, tab2 = st.tabs(["Zodiac Colors", "Season Colors" if color_season else "Discover Your Season"])

    with tab1:
        st.markdown(f"#### Colors that match your {zodiac_sign} energy:")
        st.markdown('<div class="color-palette">', unsafe_allow_html=True)

        # Show zodiac best colors
        for color in zodiac_data['best_makeup_colors']:
            st.markdown(f'<div class="color-swatch" style="background-color: {color};">{color}</div>',
                       unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        st.write(f"**Power Color:** {zodiac_data['power_color']}")

    with tab2:
        if color_season and season_data:
            st.markdown(f"#### Your {color_season} Season Palette:")

            # Blush colors
            st.markdown("**Blush Shades:**")
            blush_html = '<div class="color-palette">'
            for blush in season_data['blush'][:4]:
                blush_html += f'<div style="background-color: {blush}; padding: 0.5rem 1rem; border-radius: 0.5rem; color: white; font-weight: bold; margin: 0.25rem; display: inline-block;">{blush}</div>'
            blush_html += '</div>'
            st.markdown(blush_html, unsafe_allow_html=True)

            # Lipstick colors
            st.markdown("**Lipstick Shades:**")
            lip_html = '<div class="color-palette">'
            for lip in season_data['lipstick'][:5]:
                lip_html += f'<div style="background-color: {lip}; padding: 0.5rem 1rem; border-radius: 0.5rem; color: white; font-weight: bold; margin: 0.25rem; display: inline-block;">{lip}</div>'
            lip_html += '</div>'
            st.markdown(lip_html, unsafe_allow_html=True)

            # Best palette colors
            st.markdown(f"**Your Best {color_season} Colors:**")
            st.markdown('<div class="color-palette">', unsafe_allow_html=True)
            for i, color in enumerate(season_data['best_colors'][:8]):
                st.markdown(f'<div class="color-swatch" style="background-color: {color};"></div>',
                           unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # Metals
            st.write(f"**Best Metals:** {', '.join(season_data['metals'])}")

        else:
            st.info("You haven't set your color season yet! Take our color analysis quiz to discover your perfect palette.")
            if st.button("Take Color Quiz"):
                st.switch_page("pages/4_color_analysis.py")

    st.markdown("---")

    # Makeup looks
    st.markdown("### 💫 Signature Makeup Looks")

    look_tabs = st.tabs(["Everyday Look", "Evening Glam", "Romantic Look"])

    with look_tabs[0]:
        st.markdown(f"""
            <div class="makeup-look-card">
                <h4>☀️ Everyday {zodiac_sign} Glow</h4>
                <p>Fresh, natural, and true to your essence</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Face:**")
            st.markdown("- Light foundation or BB cream")
            st.markdown(f"- {zodiac_data['best_makeup_colors'][0]} cream blush")
            st.markdown("- Subtle highlight on high points")

            st.markdown("**Eyes:**")
            st.markdown(f"- Neutral {zodiac_data['best_makeup_colors'][1]} shadow")
            st.markdown("- Brown or black mascara")
            st.markdown("- Groomed brows")

        with col2:
            st.markdown("**Lips:**")
            st.markdown(f"- {zodiac_data['best_makeup_colors'][0]} lip tint or gloss")
            st.markdown("- Or your natural lip color enhanced")

            st.markdown("**Tips:**")
            st.info(f"This look takes 10-15 minutes and enhances your natural {zodiac_data['energy_type'].lower()} energy!")

    with look_tabs[1]:
        st.markdown(f"""
            <div class="makeup-look-card">
                <h4>✨ Evening {zodiac_sign} Glamour</h4>
                <p>Bold and dramatic - let your {zodiac_data['element']} energy shine!</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Face:**")
            st.markdown("- Full coverage foundation")
            st.markdown("- Contour and highlight")
            st.markdown(f"- Bold {zodiac_data['power_color']} blush")

            st.markdown("**Eyes:**")
            if zodiac_data['element'] in ['Fire', 'Water']:
                st.markdown("- Smoky eye with shimmer")
                st.markdown("- Winged liner")
            else:
                st.markdown("- Defined crease")
                st.markdown("- Statement liner or bold shadow")
            st.markdown("- False lashes or volumizing mascara")

        with col2:
            st.markdown("**Lips:**")
            st.markdown(f"- Bold {zodiac_data['power_color']} lip")
            st.markdown("- Or keep nude if eyes are dramatic")

            st.markdown("**Tips:**")
            st.info(f"{zodiac_data['makeup_style']} is your signature - own it!")

    with look_tabs[2]:
        st.markdown(f"""
            <div class="makeup-look-card">
                <h4>💗 Romantic {zodiac_sign} Softness</h4>
                <p>Soft, dreamy, and utterly enchanting</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Face:**")
            st.markdown("- Dewy, luminous foundation")
            st.markdown("- Soft pink or peach blush")
            st.markdown("- Glowing highlight")

            st.markdown("**Eyes:**")
            st.markdown("- Soft, blended neutrals with shimmer")
            st.markdown("- Wispy lashes")
            st.markdown("- Soft liner or none")

        with col2:
            st.markdown("**Lips:**")
            st.markdown("- Soft pink or nude with gloss")
            st.markdown("- Natural, kissable finish")

            st.markdown("**Tips:**")
            st.info("Perfect for dates and special romantic occasions!")

    st.markdown("---")

    # Product recommendations by category
    st.markdown("### 🛍️ Product Recommendations")

    product_cols = st.columns(3)

    with product_cols[0]:
        st.markdown("#### Foundation")
        if season_data:
            st.success(f"Look for: {season_data['foundation']}")
        else:
            st.info("Match your skin's undertone and type")

        st.markdown("#### Blush")
        best_blush = zodiac_data['best_makeup_colors'][0]
        st.success(f"Best shade: {best_blush}")

    with product_cols[1]:
        st.markdown("#### Eyeshadow")
        st.success(f"Power shades: {', '.join(zodiac_data['best_makeup_colors'][:2])}")

        st.markdown("#### Eyeliner")
        if season_data:
            st.success(f"Best colors: {', '.join(season_data['eyeliner'][:2])}")
        else:
            st.info("Brown or black basics")

    with product_cols[2]:
        st.markdown("#### Lipstick")
        st.success(f"Signature: {zodiac_data['power_color']}")

        st.markdown("#### Metals/Jewelry")
        if season_data:
            st.success(f"Flattering metals: {', '.join(season_data['metals'])}")
        else:
            st.info("Discover through color analysis")

    st.markdown("---")

    # Element-based tips
    st.markdown("### 💡 Element-Based Makeup Tips")

    element_tips = {
        'Fire': [
            'Bold colors suit your confident energy - don\'t be afraid to go dramatic!',
            'Quick, bold application matches your fast-paced nature',
            'Red and warm tones enhance your fiery personality',
            'Waterproof formulas keep up with your active lifestyle',
        ],
        'Earth': [
            'Quality over quantity - invest in premium products',
            'Earthy, natural tones complement your grounded energy',
            'Long-wearing formulas suit your practical nature',
            'Build your collection slowly with timeless staples',
        ],
        'Air': [
            'Experiment with trends and new techniques!',
            'Multi-use products match your versatile nature',
            'Light, breathable formulas feel comfortable',
            'Keep multiple looks in rotation to satisfy your variety-loving spirit',
        ],
        'Water': [
            'Soft, blended looks suit your flowing energy',
            'Waterproof formulas for your emotional nature',
            'Romantic, dreamy colors enhance your mystique',
            'Let your intuition guide your creative choices',
        ],
    }

    tips = element_tips.get(zodiac_data['element'], [])
    for tip in tips:
        st.info(f"💫 {tip}")

    st.markdown("---")

    # Application tips
    with st.expander("📚 Makeup Application Tips"):
        st.markdown(f"""
            ### Universal Tips for {zodiac_sign}:

            **Prep Your Canvas:**
            - Always start with clean, moisturized skin
            - Use primer for longer wear
            - Color-correct any concerns before foundation

            **Application Techniques:**
            - Blend, blend, blend! Especially for {zodiac_data['element']} signs
            - Build intensity gradually
            - Use the right tools for your desired finish

            **Setting Your Look:**
            - Set with powder only where needed
            - Use setting spray for all-day wear
            - Touch up your power color throughout the day

            **Best practices for {zodiac_data['energy_type'].lower()} energy:**
            - {zodiac_data['makeup_tip']}
        """)

    # Color season specific tips
    if color_season and season_data:
        with st.expander(f"🎨 {color_season} Season Specific Tips"):
            st.markdown("### Colors to Embrace:")
            for color in season_data['best_makeup_colors'][:5]:
                st.write(f"✨ {color}")

            st.markdown("### Colors to Avoid:")
            st.write(season_data.get('avoid_colors', 'Colors that clash with your undertone'))

            st.markdown("### Style Tips:")
            for tip in season_data.get('style_tips', [])[:2]:
                st.info(tip)


if __name__ == "__main__":
    main()
