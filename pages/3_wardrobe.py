"""
Wardrobe and color palette recommendations based on zodiac and color season.
"""

import streamlit as st
from astrology_data import ZODIAC_DATA
from color_analysis import COLOR_SEASONS

st.set_page_config(page_title="Wardrobe - AstroGlow", page_icon="👗", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .wardrobe-header {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(90deg, #a8e6cf, #ffd3b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .outfit-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #a8e6cf;
    }
    .color-palette-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem;
        color: white;
        font-weight: bold;
        text-align: center;
        min-height: 100px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .style-tip {
        background: linear-gradient(135deg, #a8e6cf 0%, #ffd3b6 100%);
        padding: 1rem;
        border-radius: 0.5rem;
        color: #333;
        margin: 0.5rem 0;
        font-weight: 500;
    }
    </style>
""", unsafe_allow_html=True)


def get_capsule_wardrobe(zodiac_sign, color_season):
    """Generate capsule wardrobe essentials."""
    zodiac_data = ZODIAC_DATA[zodiac_sign]
    season_data = COLOR_SEASONS.get(color_season, {}) if color_season else None

    essentials = {
        'Tops': [
            f"Classic white/cream blouse",
            f"{zodiac_data['wardrobe_colors'][0]} statement piece",
            "Versatile neutral sweater",
            f"{zodiac_data['wardrobe_colors'][1]} casual top",
        ],
        'Bottoms': [
            f"{zodiac_data['wardrobe_colors'][2]} trousers/jeans",
            "Classic black/dark pants",
            "Neutral skirt or second pair of pants",
        ],
        'Dresses': [
            f"{zodiac_data['wardrobe_colors'][0]} power dress",
            "Little black dress (if Winter) or neutral dress",
        ],
        'Outerwear': [
            "Neutral blazer or jacket",
            f"Coat in {zodiac_data['wardrobe_colors'][0]} or neutral",
        ],
        'Shoes': [
            "Neutral pumps or flats",
            "Casual sneakers",
            "Statement shoes in power color",
        ],
        'Accessories': [
            f"{', '.join(season_data['metals']) if season_data else 'Gold/Silver'} jewelry",
            f"{zodiac_data['wardrobe_colors'][0]} accent bag",
            "Neutral everyday bag",
        ],
    }

    return essentials


def main():
    st.markdown('<div class="wardrobe-header">👗 Your Cosmic Wardrobe Guide</div>', unsafe_allow_html=True)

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
        st.markdown(f"### {profile['name']}'s Personalized Style Guide")
        st.write(f"**Zodiac:** {zodiac_data['symbol']} {zodiac_sign}")
        if color_season:
            st.write(f"**Color Season:** {color_season}")
        st.write(f"**Style Personality:** {zodiac_data['style_personality']}")

    with col2:
        st.info(f"**Power Color:** {zodiac_data['power_color']}")
        if season_data:
            st.success(f"**Best Metals:** {', '.join(season_data['metals'])}")

    st.markdown("---")

    # Style philosophy
    st.markdown(f"""
        <div class="outfit-card">
            <h3>✨ Your {zodiac_sign} Style Philosophy</h3>
            <p><strong>Essence:</strong> {zodiac_data['style_personality']}</p>
            <p><strong>Element:</strong> {zodiac_data['element']} - {zodiac_data['energy_type']}</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Color palettes
    st.markdown("### 🎨 Your Color Palette")

    tab1, tab2, tab3 = st.tabs(["Zodiac Colors", "Season Palette" if color_season else "Get Season Colors", "Neutrals"])

    with tab1:
        st.markdown(f"#### {zodiac_sign} Power Colors")
        st.write("These colors align with your zodiac energy:")

        cols = st.columns(4)
        for i, color in enumerate(zodiac_data['wardrobe_colors']):
            with cols[i % 4]:
                st.markdown(f"""
                    <div class="color-palette-box" style="background-color: {color};">
                        {color}
                    </div>
                """, unsafe_allow_html=True)

    with tab2:
        if color_season and season_data:
            st.markdown(f"#### Your {color_season} Season Colors")

            st.markdown("**Best Colors:**")
            cols = st.columns(5)
            for i, color in enumerate(season_data['best_colors'][:10]):
                with cols[i % 5]:
                    st.markdown(f"""
                        <div class="color-palette-box" style="background-color: {color}; min-height: 80px;">
                        </div>
                    """, unsafe_allow_html=True)

            st.markdown("**Accent Colors:**")
            accent_html = ""
            for accent in season_data['accent_colors']:
                accent_html += f'<span style="background-color: {accent}; padding: 0.5rem 1rem; margin: 0.25rem; border-radius: 0.5rem; color: white; font-weight: bold; display: inline-block;">{accent}</span>'
            st.markdown(accent_html, unsafe_allow_html=True)

            st.markdown("---")
            st.markdown("**Colors to Avoid:**")
            st.write(", ".join([f"{color}" for color in season_data.get('avoid_colors', [])]))

        else:
            st.info("Discover your color season to unlock your perfect palette!")
            if st.button("Take Color Analysis Quiz"):
                st.switch_page("pages/4_color_analysis.py")

    with tab3:
        st.markdown("#### Your Neutral Foundation")
        if season_data:
            neutrals = season_data['neutrals']
        else:
            neutrals = ['Black', 'White', 'Gray', 'Navy', 'Beige']

        cols = st.columns(len(neutrals))
        for i, neutral in enumerate(neutrals):
            with cols[i]:
                st.markdown(f"""
                    <div style="text-align: center;">
                        <strong>{neutral}</strong>
                    </div>
                """, unsafe_allow_html=True)

        st.info("Build your wardrobe around these neutrals, then add your power colors!")

    st.markdown("---")

    # Capsule wardrobe
    st.markdown("### 👚 Your Capsule Wardrobe Essentials")
    st.write("Mix and match these pieces to create endless outfits aligned with your cosmic energy!")

    capsule = get_capsule_wardrobe(zodiac_sign, color_season)

    cols = st.columns(3)
    items = list(capsule.items())

    for i, (category, items_list) in enumerate(items):
        with cols[i % 3]:
            st.markdown(f"#### {category}")
            for item in items_list:
                st.markdown(f"- {item}")

    st.markdown("---")

    # Outfit formulas
    st.markdown("### 💫 Outfit Formulas")

    formula_tabs = st.tabs(["Casual", "Professional", "Evening", "Weekend"])

    with formula_tabs[0]:
        st.markdown(f"""
            <div class="outfit-card">
                <h4>☀️ Casual {zodiac_sign} Style</h4>
                <p><strong>Formula:</strong> Comfortable + {zodiac_data['style_personality']}</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            **Outfit 1:**
            - {zodiac_data['wardrobe_colors'][0]} casual top
            - Neutral jeans or pants
            - Comfortable sneakers
            - {zodiac_data['power_color']} accessory

            **Outfit 2:**
            - White/cream basic
            - {zodiac_data['wardrobe_colors'][1]} bottoms
            - Casual shoes
            - Statement jewelry in your best metal
        """)

    with formula_tabs[1]:
        st.markdown(f"""
            <div class="outfit-card">
                <h4>💼 Professional {zodiac_sign} Power</h4>
                <p><strong>Formula:</strong> Polished + Powerful</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            **Outfit 1:**
            - {zodiac_data['power_color']} blazer or power piece
            - Neutral blouse
            - Classic trousers
            - Professional shoes

            **Outfit 2:**
            - Complete suit in neutral
            - {zodiac_data['wardrobe_colors'][0]} accent (scarf, jewelry)
            - Classic pumps
        """)

    with formula_tabs[2]:
        st.markdown(f"""
            <div class="outfit-card">
                <h4>✨ Evening {zodiac_sign} Glamour</h4>
                <p><strong>Formula:</strong> Dramatic + {zodiac_data['energy_type']}</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            **Outfit 1:**
            - {zodiac_data['power_color']} dress or statement piece
            - {season_data['metals'][0] if season_data else 'Gold/Silver'} jewelry
            - Elegant heels
            - Clutch in complementary color

            **Outfit 2:**
            - Little black dress (or neutral)
            - Bold {zodiac_data['power_color']} accessories
            - Statement shoes
        """)

    with formula_tabs[3]:
        st.markdown(f"""
            <div class="outfit-card">
                <h4>🌿 Weekend {zodiac_sign} Vibes</h4>
                <p><strong>Formula:</strong> Relaxed + True to you</p>
            </div>
        """, unsafe_allow_html=True)

        element_weekend = {
            'Fire': 'Athletic wear with bold colors, perfect for active adventures',
            'Earth': 'Comfortable naturals, cozy layers, quality basics',
            'Air': 'Light, flowy pieces that move with you',
            'Water': 'Soft, comfortable fabrics in calming colors',
        }

        st.write(element_weekend.get(zodiac_data['element'], 'Comfortable weekend style'))

    st.markdown("---")

    # Element-based style tips
    st.markdown("### 💡 Style Tips for Your Element")

    element_style = {
        'Fire': {
            'vibe': 'Bold, athletic, confident',
            'tips': [
                'Don\'t shy away from bold patterns and colors',
                'Athletic and sporty pieces suit your energy',
                'Statement pieces over subtle details',
                'Comfortable clothes that allow movement',
            ],
            'avoid': 'Overly delicate or restrictive pieces',
        },
        'Earth': {
            'vibe': 'Classic, quality, timeless',
            'tips': [
                'Invest in quality pieces that last',
                'Natural fabrics like cotton, linen, wool',
                'Earthy, grounded color palette',
                'Classic styles over trendy pieces',
            ],
            'avoid': 'Fast fashion and disposable trends',
        },
        'Air': {
            'vibe': 'Versatile, trendy, eclectic',
            'tips': [
                'Mix patterns and textures freely',
                'Light, breathable fabrics',
                'Experiment with current trends',
                'Layering is your friend',
            ],
            'avoid': 'Heavy, restrictive clothing',
        },
        'Water': {
            'vibe': 'Flowing, romantic, intuitive',
            'tips': [
                'Soft, flowing fabrics and silhouettes',
                'Romantic details like ruffles or draping',
                'Follow your intuition on what feels right',
                'Comfortable, gentle against skin',
            ],
            'avoid': 'Stiff, structured pieces',
        },
    }

    style_guide = element_style.get(zodiac_data['element'], {})

    st.markdown(f"#### {zodiac_data['element']} Element Style: {style_guide.get('vibe', '')}")

    for tip in style_guide.get('tips', []):
        st.markdown(f'<div class="style-tip">✨ {tip}</div>', unsafe_allow_html=True)

    avoid_text = style_guide.get('avoid', "Styles that don't feel like you")
    st.warning(f"⚠️ Avoid: {avoid_text}")

    st.markdown("---")

    # Shopping guide
    st.markdown("### 🛍️ Smart Shopping Guide")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Building Your Wardrobe")
        st.markdown("""
            1. **Start with neutrals** - Build a foundation
            2. **Add power colors** - Incorporate your zodiac colors
            3. **Include season colors** - Add your best shades
            4. **Accessories** - Elevate with the right metals and accents
            5. **Quality over quantity** - Especially for Earth signs!
        """)

    with col2:
        st.markdown("#### Before You Buy Checklist")
        st.markdown(f"""
            ✅ Is it in my color palette?
            ✅ Does it match my {zodiac_data['style_personality']} style?
            ✅ Can I create 3+ outfits with it?
            ✅ Does it fit my {zodiac_data['element']} element needs?
            ✅ Is it practical for my lifestyle?
        """)

    st.markdown("---")

    # Seasonal adjustments
    with st.expander("🌸 Seasonal Style Adjustments"):
        st.markdown("""
            ### Spring/Summer:
            - Lighter fabrics and breathable materials
            - Brighter versions of your power colors
            - Flowing, loose silhouettes
            - Open-toed shoes and sandals

            ### Fall/Winter:
            - Rich, deep versions of your colors
            - Layering pieces in your palette
            - Luxurious textures (for Earth signs especially)
            - Cozy knits and structured pieces
        """)

    # Accessory guide
    with st.expander("💍 Accessory Guide"):
        st.markdown(f"""
            ### Jewelry:
            - **Best metals:** {', '.join(season_data['metals']) if season_data else 'Gold or Silver based on undertone'}
            - **Style:** {zodiac_data['style_personality']}
            - **Power stone:** Associated with {zodiac_sign}

            ### Bags:
            - Classic neutral for everyday
            - {zodiac_data['power_color']} statement bag
            - Quality over quantity

            ### Scarves & Extras:
            - Use to add power colors to neutral outfits
            - {season_data['patterns'] if season_data else 'Patterns that suit your style'}
        """)

    st.info(f"💫 Remember: Fashion is about expressing your unique {zodiac_sign} energy while feeling confident and comfortable!")


if __name__ == "__main__":
    main()
