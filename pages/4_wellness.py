"""
Wellness and self-care recommendations based on zodiac sign.
"""

import streamlit as st
from astrology_data import ZODIAC_DATA
from datetime import datetime

st.set_page_config(page_title="Wellness - AstroGlow", page_icon="🧘", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .wellness-header {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(90deg, #a8e6cf, #dcedc1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .wellness-card {
        background: linear-gradient(135deg, #a8e6cf 0%, #dcedc1 100%);
        padding: 2rem;
        border-radius: 1rem;
        color: #333;
        margin: 1rem 0;
    }
    .practice-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #a8e6cf;
    }
    .ritual-box {
        background-color: #fff;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
""", unsafe_allow_html=True)


def get_wellness_routine(zodiac_sign):
    """Generate personalized wellness routine."""
    zodiac_data = ZODIAC_DATA[zodiac_sign]
    element = zodiac_data['element']

    element_practices = {
        'Fire': {
            'movement': ['HIIT workouts', 'Running', 'Boxing', 'Dance cardio', 'Hot yoga'],
            'mindfulness': ['Dynamic meditation', 'Breathwork (cooling breath)', 'Martial arts'],
            'nutrition': ['Cooling foods', 'Anti-inflammatory diet', 'Plenty of water'],
            'rest': ['Active recovery days', 'Cold showers', 'Evening wind-down routine'],
        },
        'Earth': {
            'movement': ['Hiking', 'Weight training', 'Pilates', 'Walking', 'Gardening'],
            'mindfulness': ['Grounding meditation', 'Nature connection', 'Body scan'],
            'nutrition': ['Whole foods', 'Root vegetables', 'Consistent meal times'],
            'rest': ['Regular sleep schedule', 'Massage', 'Forest bathing'],
        },
        'Air': {
            'movement': ['Yoga', 'Cycling', 'Dancing', 'Group fitness', 'Swimming'],
            'mindfulness': ['Breath-focused meditation', 'Journaling', 'Sound healing'],
            'nutrition': ['Light, fresh foods', 'Variety in diet', 'Stay hydrated'],
            'rest': ['Consistent bedtime', 'Reading', 'Gentle stretching'],
        },
        'Water': {
            'movement': ['Swimming', 'Water aerobics', 'Yin yoga', 'Tai chi', 'Walking by water'],
            'mindfulness': ['Guided meditation', 'Visualization', 'Crystal healing', 'Moon rituals'],
            'nutrition': ['Hydrating foods', 'Herbal teas', 'Intuitive eating'],
            'rest': ['Bath rituals', 'Dream journaling', 'Gentle music'],
        },
    }

    return element_practices.get(element, element_practices['Earth'])


def main():
    st.markdown('<div class="wellness-header">🧘 Your Cosmic Wellness Guide</div>', unsafe_allow_html=True)

    # Check if user has profile
    if not st.session_state.get('profile_complete'):
        st.warning("Please create your profile first to get personalized recommendations!")
        if st.button("Create Profile"):
            st.switch_page("app.py")
        return

    profile = st.session_state.user_profile
    zodiac_sign = profile['zodiac_sign']

    zodiac_data = ZODIAC_DATA[zodiac_sign]

    # Header
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown(f"### {profile['name']}'s Wellness Journey")
        st.write(f"**Zodiac:** {zodiac_data['symbol']} {zodiac_sign}")
        st.write(f"**Element:** {zodiac_data['element']} - {zodiac_data['energy_type']}")

    with col2:
        st.info(f"**Today's Practice:**\n{zodiac_data['wellness_practice']}")

    st.markdown("---")

    # Wellness philosophy
    st.markdown(f"""
        <div class="wellness-card">
            <h3>✨ Your {zodiac_sign} Wellness Philosophy</h3>
            <p>{zodiac_data['wellness_practice']}</p>
            <p><strong>Self-Care Ritual:</strong> {zodiac_data['self_care_ritual']}</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Element-based wellness
    wellness = get_wellness_routine(zodiac_sign)

    st.markdown(f"### 💫 {zodiac_data['element']} Element Wellness Plan")

    tab1, tab2, tab3, tab4 = st.tabs(["🏃 Movement", "🧘 Mindfulness", "🥗 Nutrition", "😴 Rest & Recovery"])

    with tab1:
        st.markdown(f"#### Movement for {zodiac_data['element']} Signs")

        st.markdown(f"""
            <div class="practice-card">
                <p>As a {zodiac_data['element']} sign, you thrive with specific types of physical activity
                that complement your natural energy.</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("**Recommended Activities:**")
        for activity in wellness['movement']:
            st.markdown(f"""
                <div class="ritual-box">
                    ✨ {activity}
                </div>
            """, unsafe_allow_html=True)

        element_movement_tips = {
            'Fire': 'Channel your intense energy into vigorous activities. Remember to cool down properly!',
            'Earth': 'Consistent, grounded movement suits you best. Build strength and stability.',
            'Air': 'Variety keeps you engaged. Mix different activities and enjoy group settings.',
            'Water': 'Gentle, flowing movement honors your nature. Listen to your body\'s needs.',
        }

        st.info(f"💡 {element_movement_tips[zodiac_data['element']]}")

    with tab2:
        st.markdown(f"#### Mindfulness for {zodiac_data['element']} Signs")

        st.markdown(f"""
            <div class="practice-card">
                <p>Meditation and mindfulness practices that resonate with your {zodiac_data['element']} energy.</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("**Recommended Practices:**")
        for practice in wellness['mindfulness']:
            st.markdown(f"""
                <div class="ritual-box">
                    ✨ {practice}
                </div>
            """, unsafe_allow_html=True)

        # Simple meditation guide
        with st.expander("🧘 Quick 5-Minute Meditation for " + zodiac_sign):
            if zodiac_data['element'] == 'Fire':
                st.markdown("""
                    1. Sit comfortably, spine tall
                    2. Take 3 deep breaths, imagining cooling blue light
                    3. Focus on your breath, counting to 4 on inhale, 4 on exhale
                    4. When thoughts arise (they will!), acknowledge and return to breath
                    5. End with 3 cooling breaths
                """)
            elif zodiac_data['element'] == 'Earth':
                st.markdown("""
                    1. Sit or stand with feet firmly on ground
                    2. Feel the support of the earth beneath you
                    3. Scan your body from feet to head
                    4. Breathe deeply, feeling grounded and stable
                    5. End with gratitude for your body
                """)
            elif zodiac_data['element'] == 'Air':
                st.markdown("""
                    1. Find a comfortable seat
                    2. Focus entirely on the sensation of breath
                    3. Notice the air entering and leaving
                    4. Count breaths 1-10, then repeat
                    5. End feeling light and clear
                """)
            else:  # Water
                st.markdown("""
                    1. Sit comfortably, eyes closed
                    2. Imagine yourself by calm water
                    3. Visualize gentle waves matching your breath
                    4. Let emotions flow through like water
                    5. End feeling peaceful and renewed
                """)

    with tab3:
        st.markdown(f"#### Nutrition for {zodiac_data['element']} Signs")

        st.markdown(f"""
            <div class="practice-card">
                <p>Nutritional guidance aligned with your {zodiac_data['element']} constitution.</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("**Nutrition Guidelines:**")
        for guideline in wellness['nutrition']:
            st.markdown(f"""
                <div class="ritual-box">
                    ✨ {guideline}
                </div>
            """, unsafe_allow_html=True)

        element_nutrition = {
            'Fire': {
                'eat_more': ['Cooling fruits', 'Leafy greens', 'Coconut', 'Cucumber', 'Mint'],
                'eat_less': ['Spicy foods', 'Caffeine', 'Alcohol', 'Fried foods'],
                'tip': 'Balance your fire with cooling, anti-inflammatory foods',
            },
            'Earth': {
                'eat_more': ['Root vegetables', 'Whole grains', 'Lean proteins', 'Healthy fats'],
                'eat_less': ['Processed foods', 'Excessive sugar', 'Fast food'],
                'tip': 'Stick to whole, natural foods and consistent meal times',
            },
            'Air': {
                'eat_more': ['Fresh vegetables', 'Fruits', 'Whole grains', 'Nuts', 'Seeds'],
                'eat_less': ['Heavy, greasy foods', 'Excessive dairy'],
                'tip': 'Keep meals light and varied. Don\'t skip meals due to busy schedule!',
            },
            'Water': {
                'eat_more': ['Hydrating foods', 'Fish', 'Seaweed', 'Fruits', 'Herbal teas'],
                'eat_less': ['Excessive salt', 'Dehydrating foods', 'Alcohol'],
                'tip': 'Listen to your intuition about what your body needs',
            },
        }

        nutrition = element_nutrition[zodiac_data['element']]

        col1, col2 = st.columns(2)
        with col1:
            st.success("**Eat More:**\n" + "\n".join([f"- {food}" for food in nutrition['eat_more']]))
        with col2:
            st.warning("**Eat Less:**\n" + "\n".join([f"- {food}" for food in nutrition['eat_less']]))

        st.info(f"💡 {nutrition['tip']}")

    with tab4:
        st.markdown(f"#### Rest & Recovery for {zodiac_data['element']} Signs")

        st.markdown(f"""
            <div class="practice-card">
                <p>Rest and recovery practices to recharge your {zodiac_data['element']} energy.</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("**Recovery Practices:**")
        for practice in wellness['rest']:
            st.markdown(f"""
                <div class="ritual-box">
                    ✨ {practice}
                </div>
            """, unsafe_allow_html=True)

        st.markdown("#### Sleep Recommendations")
        sleep_tips = {
            'Fire': 'Cool room, calming routine. Your active mind needs wind-down time!',
            'Earth': 'Consistent schedule is key. Create a comfortable, quality sleep environment.',
            'Air': 'Quiet the mental chatter with journaling before bed. Stick to a schedule.',
            'Water': 'Honor your natural rhythms. Bath before bed. Track dreams.',
        }

        st.info(f"💤 {sleep_tips[zodiac_data['element']]}")

    st.markdown("---")

    # Self-care rituals
    st.markdown("### 🌟 Daily Self-Care Rituals")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Morning Ritual")
        st.markdown(f"""
            <div class="practice-card">
                <p><strong>{zodiac_data['self_care_ritual']}</strong></p>
                <p>{zodiac_data['best_skincare_time']}</p>
                <ol>
                    <li>Wake up and stretch</li>
                    <li>Hydrate with water</li>
                    <li>5-minute meditation or movement</li>
                    <li>Nourishing breakfast</li>
                    <li>Set intention for the day</li>
                </ol>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("#### Evening Ritual")
        st.markdown(f"""
            <div class="practice-card">
                <p><strong>Wind Down Your {zodiac_data['element']} Energy</strong></p>
                <ol>
                    <li>Digital sunset (1 hour before bed)</li>
                    <li>Gentle movement or stretching</li>
                    <li>Skincare routine</li>
                    <li>Journaling or reflection</li>
                    <li>Meditation or reading</li>
                </ol>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Aromatherapy
    st.markdown("### 🌸 Aromatherapy for Your Sign")

    st.write(f"**Your Signature Scents:** {', '.join(zodiac_data['fragrance_notes'])}")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**For Energy:**")
        energizing = ['Citrus', 'Peppermint', 'Rosemary', 'Ginger']
        st.write(", ".join([note for note in energizing if note in zodiac_data['fragrance_notes']] or energizing[:2]))

    with col2:
        st.markdown("**For Relaxation:**")
        relaxing = ['Lavender', 'Chamomile', 'Sandalwood', 'Vanilla']
        st.write(", ".join([note for note in relaxing if note in zodiac_data['fragrance_notes']] or relaxing[:2]))

    with col3:
        st.markdown("**For Balance:**")
        balancing = ['Rose', 'Frankincense', 'Geranium', 'Ylang Ylang']
        st.write(", ".join([note for note in balancing if note in zodiac_data['fragrance_notes']] or balancing[:2]))

    st.info("💡 Use essential oils in diffusers, bath, or diluted on pulse points")

    st.markdown("---")

    # Moon phases (for Water signs especially)
    if zodiac_data['element'] == 'Water':
        st.markdown("### 🌙 Moon Phase Rituals")
        st.markdown("""
            As a Water sign, you're deeply connected to lunar cycles:

            **New Moon:** Set intentions, start new habits, plant seeds
            **Waxing Moon:** Build energy, take action, nourish growth
            **Full Moon:** Release, celebrate, recharge
            **Waning Moon:** Let go, rest, reflect
        """)

    # Stress management
    st.markdown("### 💆 Stress Management")

    stress_tips = {
        'Fire': [
            'Channel stress into physical activity',
            'Practice cooling breath techniques',
            'Take short breaks to prevent burnout',
            'Express yourself - don\'t bottle up emotions',
        ],
        'Earth': [
            'Maintain your routines even when stressed',
            'Get outside in nature',
            'Use grounding techniques',
            'Don\'t over-commit - it\'s okay to say no',
        ],
        'Air': [
            'Journal to organize swirling thoughts',
            'Practice focused breathing',
            'Limit information overload',
            'Connect with friends - don\'t isolate',
        ],
        'Water': [
            'Allow yourself to feel emotions',
            'Take a bath or shower to reset',
            'Creative expression helps process stress',
            'Set energetic boundaries with others',
        ],
    }

    tips = stress_tips[zodiac_data['element']]
    for tip in tips:
        st.markdown(f"""
            <div class="ritual-box">
                💫 {tip}
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Weekly wellness planner
    with st.expander("📅 Weekly Wellness Planner Template"):
        st.markdown(f"""
            Create your personalized weekly plan aligned with your {zodiac_sign} energy:

            **Monday:** {wellness['movement'][0]} + {wellness['mindfulness'][0]}
            **Tuesday:** {wellness['movement'][1]} + Self-care ritual
            **Wednesday:** {wellness['movement'][2]} + {wellness['mindfulness'][1]}
            **Thursday:** {wellness['movement'][0]} + Rest focus
            **Friday:** {wellness['movement'][3] if len(wellness['movement']) > 3 else wellness['movement'][0]} + Social wellness
            **Saturday:** {wellness['movement'][4] if len(wellness['movement']) > 4 else wellness['movement'][1]} + {zodiac_data['self_care_ritual']}
            **Sunday:** Rest + {wellness['rest'][0]} + Meal prep
        """)

    st.success(f"💫 Remember: Wellness is a journey, not a destination. Honor your {zodiac_sign} nature and be patient with yourself!")


if __name__ == "__main__":
    main()
