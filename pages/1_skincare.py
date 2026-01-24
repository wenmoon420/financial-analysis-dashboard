"""
Skincare recommendations page based on zodiac sign and skin type.
"""

import streamlit as st
from astrology_data import ZODIAC_DATA

st.set_page_config(page_title="Skincare - AstroGlow", page_icon="🧴", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .skincare-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #667eea;
        margin-bottom: 2rem;
    }
    .routine-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 1rem;
        color: white;
        margin: 1rem 0;
    }
    .product-recommendation {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #764ba2;
    }
    .ingredient-tag {
        display: inline-block;
        background-color: #e8daef;
        color: #5b2c6f;
        padding: 0.5rem 1rem;
        border-radius: 2rem;
        margin: 0.25rem;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)


def get_skincare_routine(zodiac_sign, skin_type):
    """Generate personalized skincare routine."""
    zodiac_data = ZODIAC_DATA[zodiac_sign]

    # Base routine structure
    morning_routine = {
        'Cleanser': get_cleanser_rec(skin_type, zodiac_data),
        'Toner': get_toner_rec(skin_type, zodiac_data),
        'Serum': get_serum_rec(skin_type, zodiac_data, 'morning'),
        'Moisturizer': get_moisturizer_rec(skin_type, zodiac_data),
        'SPF': 'Broad spectrum SPF 30+ (non-negotiable for all signs!)',
    }

    evening_routine = {
        'Cleanser': get_cleanser_rec(skin_type, zodiac_data),
        'Exfoliant': get_exfoliant_rec(skin_type, zodiac_data),
        'Treatment': get_treatment_rec(skin_type, zodiac_data),
        'Serum': get_serum_rec(skin_type, zodiac_data, 'evening'),
        'Eye Cream': 'Nourishing eye cream with peptides or caffeine',
        'Night Cream': get_night_cream_rec(skin_type, zodiac_data),
    }

    weekly_treatments = get_weekly_treatments(skin_type, zodiac_data)

    return morning_routine, evening_routine, weekly_treatments


def get_cleanser_rec(skin_type, zodiac_data):
    """Get cleanser recommendation based on skin type."""
    cleansers = {
        'Dry': f'Creamy, hydrating cleanser with {zodiac_data["key_ingredients"][0].lower()}',
        'Oily': f'Gel or foaming cleanser with {zodiac_data["key_ingredients"][1].lower()}',
        'Combination': f'Gentle gel cleanser balanced for your {zodiac_data["element"]} energy',
        'Normal': f'Mild daily cleanser with {zodiac_data["key_ingredients"][0].lower()}',
        'Sensitive': f'Ultra-gentle, fragrance-free cleanser with soothing {zodiac_data["key_ingredients"][0].lower()}',
    }
    return cleansers.get(skin_type, 'Gentle daily cleanser')


def get_toner_rec(skin_type, zodiac_data):
    """Get toner recommendation."""
    toners = {
        'Dry': 'Hydrating toner with hyaluronic acid',
        'Oily': 'Balancing toner with niacinamide or witch hazel',
        'Combination': 'pH-balancing toner',
        'Normal': 'Essence-type toner for hydration',
        'Sensitive': 'Soothing toner with centella or rose water',
    }
    return toners.get(skin_type, 'Hydrating essence')


def get_serum_rec(skin_type, zodiac_data, time):
    """Get serum recommendation."""
    if time == 'morning':
        return f'Antioxidant serum with Vitamin C (perfect for {zodiac_data["element"]} signs)'
    else:
        return f'Targeted treatment serum with {zodiac_data["key_ingredients"][2].lower()}'


def get_moisturizer_rec(skin_type, zodiac_data):
    """Get moisturizer recommendation."""
    moisturizers = {
        'Dry': 'Rich, emollient moisturizer with ceramides and hyaluronic acid',
        'Oily': 'Lightweight, oil-free gel moisturizer',
        'Combination': 'Balanced lotion suitable for mixed skin',
        'Normal': 'Medium-weight daily moisturizer',
        'Sensitive': 'Gentle, fragrance-free moisturizer with minimal ingredients',
    }
    return moisturizers.get(skin_type, 'Daily moisturizer')


def get_night_cream_rec(skin_type, zodiac_data):
    """Get night cream recommendation."""
    return f'Nourishing night cream enriched with {zodiac_data["key_ingredients"][0].lower()} and peptides'


def get_exfoliant_rec(skin_type, zodiac_data):
    """Get exfoliant recommendation."""
    exfoliants = {
        'Dry': 'Gentle enzyme exfoliant (2x/week)',
        'Oily': 'BHA (salicylic acid) exfoliant (3x/week)',
        'Combination': 'AHA/BHA combination (2-3x/week)',
        'Normal': 'Gentle AHA exfoliant (2x/week)',
        'Sensitive': 'Very gentle PHA exfoliant (1-2x/week)',
    }
    return exfoliants.get(skin_type, 'Gentle exfoliant 2x/week')


def get_treatment_rec(skin_type, zodiac_data):
    """Get treatment recommendation."""
    if zodiac_data['element'] in ['Fire', 'Air']:
        return 'Calming treatment to balance your energetic nature'
    else:
        return 'Nourishing treatment to enhance your grounded energy'


def get_weekly_treatments(skin_type, zodiac_data):
    """Get weekly treatment recommendations."""
    base_treatments = {
        'Dry': ['Hydrating sheet mask', 'Nourishing oil treatment'],
        'Oily': ['Clay mask', 'Pore-refining treatment'],
        'Combination': ['T-zone clay mask', 'Hydrating cream mask on dry areas'],
        'Normal': ['Brightening mask', 'Overnight sleeping mask'],
        'Sensitive': ['Soothing sheet mask', 'Calming gel mask'],
    }

    treatments = base_treatments.get(skin_type, ['Weekly face mask'])
    treatments.append(f'{zodiac_data["element"]}-element balancing ritual')

    return treatments


def main():
    st.markdown('<div class="skincare-header">🧴 Your Personalized Skincare Routine</div>', unsafe_allow_html=True)

    # Check if user has profile
    if not st.session_state.get('profile_complete'):
        st.warning("Please create your profile first to get personalized recommendations!")
        if st.button("Create Profile"):
            st.switch_page("app.py")
        return

    profile = st.session_state.user_profile
    zodiac_sign = profile['zodiac_sign']
    skin_type = profile['skin_type']

    zodiac_data = ZODIAC_DATA[zodiac_sign]

    # Header with user info
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown(f"### {profile['name']}'s Cosmic Skincare Guide")
        st.write(f"**Zodiac:** {zodiac_data['symbol']} {zodiac_sign} ({zodiac_data['element']} element)")
        st.write(f"**Skin Type:** {skin_type}")

    with col2:
        st.info(f"**Best skincare time:** {zodiac_data['best_skincare_time']}")

    st.markdown("---")

    # Skincare philosophy
    st.markdown(f"""
        <div class="routine-card">
            <h3>✨ Your {zodiac_sign} Skincare Philosophy</h3>
            <p>{zodiac_data['skincare_tip']}</p>
            <p><strong>Focus:</strong> {zodiac_data['skincare_focus']}</p>
        </div>
    """, unsafe_allow_html=True)

    # Key ingredients
    st.markdown("### 🌿 Your Power Ingredients")
    st.markdown("These ingredients align with your zodiac energy:")

    cols = st.columns(3)
    for i, ingredient in enumerate(zodiac_data['key_ingredients']):
        with cols[i % 3]:
            st.markdown(f'<span class="ingredient-tag">{ingredient}</span>', unsafe_allow_html=True)

    st.markdown("---")

    # Routines
    morning, evening, weekly = get_skincare_routine(zodiac_sign, skin_type)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### ☀️ Morning Routine")
        for step, product in morning.items():
            st.markdown(f"""
                <div class="product-recommendation">
                    <strong>{step}</strong><br/>
                    {product}
                </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 🌙 Evening Routine")
        for step, product in evening.items():
            st.markdown(f"""
                <div class="product-recommendation">
                    <strong>{step}</strong><br/>
                    {product}
                </div>
            """, unsafe_allow_html=True)

    # Weekly treatments
    st.markdown("### ⭐ Weekly Treatments")
    for treatment in weekly:
        st.markdown(f"- {treatment}")

    st.markdown("---")

    # Tips based on element
    st.markdown("### 💡 Element-Based Skincare Tips")

    element_tips = {
        'Fire': [
            'Your fiery energy can cause inflammation - focus on calming ingredients',
            'Don\'t over-exfoliate! Your enthusiasm can lead to over-treating',
            'Morning routines align with your peak energy',
            'Quick, effective products match your fast-paced nature',
        ],
        'Earth': [
            'You appreciate quality and routine - invest in proven products',
            'Stick to a consistent schedule for best results',
            'Natural, organic ingredients appeal to your earthy nature',
            'Take time to enjoy the sensory experience of skincare',
        ],
        'Air': [
            'You love variety - rotate different products to keep it interesting',
            'Multi-tasking products suit your efficient nature',
            'Stay hydrated! Air signs can have dehydrated skin',
            'Keep your routine flexible and adaptable',
        ],
        'Water': [
            'Your skin responds to your emotions - stress shows quickly',
            'Hydration is key! Drink plenty of water',
            'Evening routines and moon rituals enhance your water energy',
            'Gentle, nurturing products suit your sensitive nature',
        ],
    }

    tips = element_tips.get(zodiac_data['element'], [])
    for tip in tips:
        st.info(f"💫 {tip}")

    st.markdown("---")

    # Seasonal adjustments
    with st.expander("🌤️ Seasonal Skincare Adjustments"):
        st.markdown("""
            **Spring/Summer:**
            - Lighter textures and gel formulations
            - Increase SPF protection
            - Add antioxidants for sun protection
            - Exfoliate more frequently for sun exposure prep

            **Fall/Winter:**
            - Richer, more emollient products
            - Add facial oils for extra nourishment
            - Gentle exfoliation to combat dryness
            - Focus on barrier repair
        """)

    # Product recommendations note
    st.info("💡 **Tip:** Always patch test new products and introduce them one at a time!")


if __name__ == "__main__":
    main()
