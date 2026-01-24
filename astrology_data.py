"""
Astrology data module containing zodiac sign information and beauty recommendations.
"""

from datetime import datetime


def get_zodiac_sign(month, day):
    """
    Determine zodiac sign based on birth month and day.

    Args:
        month: Birth month (1-12)
        day: Birth day (1-31)

    Returns:
        str: Zodiac sign name
    """
    zodiac_dates = [
        ('Capricorn', (12, 22), (1, 19)),
        ('Aquarius', (1, 20), (2, 18)),
        ('Pisces', (2, 19), (3, 20)),
        ('Aries', (3, 21), (4, 19)),
        ('Taurus', (4, 20), (5, 20)),
        ('Gemini', (5, 21), (6, 20)),
        ('Cancer', (6, 21), (7, 22)),
        ('Leo', (7, 23), (8, 22)),
        ('Virgo', (8, 23), (9, 22)),
        ('Libra', (9, 23), (10, 22)),
        ('Scorpio', (10, 23), (11, 21)),
        ('Sagittarius', (11, 22), (12, 21)),
    ]

    for sign, (start_month, start_day), (end_month, end_day) in zodiac_dates:
        if (month == start_month and day >= start_day) or (month == end_month and day <= end_day):
            return sign

    return 'Capricorn'  # Default fallback


# Comprehensive zodiac data with beauty recommendations
ZODIAC_DATA = {
    'Aries': {
        'symbol': '♈',
        'element': 'Fire',
        'ruling_planet': 'Mars',
        'color': '#E74C3C',
        'secondary_color': '#C0392B',
        'power_color': 'Red',
        'energy_type': 'Dynamic & Bold',
        'today_focus': 'Energizing & Radiant',

        # Skincare
        'skincare_focus': 'Anti-Inflammatory',
        'skincare_tip': 'Aries tend to have sensitive skin that reacts quickly. Focus on calming, anti-inflammatory products.',
        'key_ingredients': ['Aloe Vera', 'Chamomile', 'Centella Asiatica', 'Green Tea', 'Niacinamide', 'Calendula'],
        'best_skincare_time': 'Morning (align with your fiery energy)',

        # Makeup
        'makeup_style': 'Bold & Daring',
        'makeup_tip': 'Embrace bold lips and strong brows. You can pull off daring looks that others shy away from.',
        'best_makeup_colors': ['Red', 'Coral', 'Bronze', 'Gold'],

        # Wellness
        'wellness_practice': 'High-intensity workouts or competitive sports to channel your fiery energy.',
        'self_care_ritual': 'Morning power workout',
        'fragrance_notes': ['Citrus', 'Ginger', 'Black Pepper', 'Cinnamon'],

        # Wardrobe
        'wardrobe_colors': ['Red', 'White', 'Black', 'Orange'],
        'style_personality': 'Bold, sporty, and confident',
    },

    'Taurus': {
        'symbol': '♉',
        'element': 'Earth',
        'ruling_planet': 'Venus',
        'color': '#27AE60',
        'secondary_color': '#229954',
        'power_color': 'Green',
        'energy_type': 'Grounded & Luxurious',
        'today_focus': 'Self-Care & Indulgence',

        # Skincare
        'skincare_focus': 'Hydration & Luxury',
        'skincare_tip': 'Indulge in rich, nourishing textures. Taurus appreciates quality and sensory pleasure.',
        'key_ingredients': ['Hyaluronic Acid', 'Rose', 'Avocado Oil', 'Honey', 'Shea Butter', 'Ceramides'],
        'best_skincare_time': 'Evening (relaxing ritual)',

        # Makeup
        'makeup_style': 'Natural & Polished',
        'makeup_tip': 'Enhance your natural beauty with earthy tones and dewy finishes. Quality over quantity.',
        'best_makeup_colors': ['Nude', 'Rose', 'Earth Tones', 'Copper'],

        # Wellness
        'wellness_practice': 'Yoga, nature walks, and spa treatments. Focus on sensory experiences.',
        'self_care_ritual': 'Luxurious bath with essential oils',
        'fragrance_notes': ['Rose', 'Vanilla', 'Sandalwood', 'Patchouli'],

        # Wardrobe
        'wardrobe_colors': ['Green', 'Pink', 'Earth Tones', 'Cream'],
        'style_personality': 'Classic, elegant, and timeless',
    },

    'Gemini': {
        'symbol': '♊',
        'element': 'Air',
        'ruling_planet': 'Mercury',
        'color': '#F39C12',
        'secondary_color': '#D68910',
        'power_color': 'Yellow',
        'energy_type': 'Versatile & Playful',
        'today_focus': 'Experimentation & Fun',

        # Skincare
        'skincare_focus': 'Multi-Tasking',
        'skincare_tip': 'Gemini loves variety! Try multi-purpose products and switch up your routine seasonally.',
        'key_ingredients': ['Vitamin C', 'Niacinamide', 'AHA/BHA', 'Antioxidants', 'Peptides', 'Retinol'],
        'best_skincare_time': 'Flexible (morning or night)',

        # Makeup
        'makeup_style': 'Experimental & Trendy',
        'makeup_tip': 'Mix and match! Try new trends and color combinations. Embrace your playful side.',
        'best_makeup_colors': ['Yellow', 'Coral', 'Lilac', 'Turquoise'],

        # Wellness
        'wellness_practice': 'Dancing, cycling, or group fitness classes. Keep it social and varied.',
        'self_care_ritual': 'Journaling or creative expression',
        'fragrance_notes': ['Lavender', 'Lemon', 'Mint', 'Eucalyptus'],

        # Wardrobe
        'wardrobe_colors': ['Yellow', 'Light Blue', 'White', 'Multi-color'],
        'style_personality': 'Eclectic, trendy, and versatile',
    },

    'Cancer': {
        'symbol': '♋',
        'element': 'Water',
        'ruling_planet': 'Moon',
        'color': '#AED6F1',
        'secondary_color': '#85C1E9',
        'power_color': 'Silver',
        'energy_type': 'Nurturing & Intuitive',
        'today_focus': 'Emotional Wellness',

        # Skincare
        'skincare_focus': 'Gentle & Soothing',
        'skincare_tip': 'Cancer has sensitive skin that responds to emotions. Use gentle, comforting products.',
        'key_ingredients': ['Chamomile', 'Oat', 'Cucumber', 'Aloe', 'Rose Water', 'Calendula'],
        'best_skincare_time': 'Night (with the moon)',

        # Makeup
        'makeup_style': 'Soft & Romantic',
        'makeup_tip': 'Embrace soft, romantic looks with pearlescent finishes and gentle colors.',
        'best_makeup_colors': ['Silver', 'Pearl', 'Soft Pink', 'Seafoam'],

        # Wellness
        'wellness_practice': 'Swimming, meditation, or moon rituals. Connect with water and emotions.',
        'self_care_ritual': 'Candlelit evening routine',
        'fragrance_notes': ['Jasmine', 'Gardenia', 'Coconut', 'Sea Salt'],

        # Wardrobe
        'wardrobe_colors': ['Silver', 'White', 'Light Blue', 'Cream'],
        'style_personality': 'Comfortable, feminine, and nostalgic',
    },

    'Leo': {
        'symbol': '♌',
        'element': 'Fire',
        'ruling_planet': 'Sun',
        'color': '#F4D03F',
        'secondary_color': '#F7DC6F',
        'power_color': 'Gold',
        'energy_type': 'Confident & Radiant',
        'today_focus': 'Shine Bright',

        # Skincare
        'skincare_focus': 'Brightening & Glow',
        'skincare_tip': 'Leos deserve to glow! Focus on brightening treatments and luxurious gold-infused products.',
        'key_ingredients': ['Vitamin C', 'Gold', 'Turmeric', 'Mica', 'Niacinamide', 'Argan Oil'],
        'best_skincare_time': 'Morning (greet the sun)',

        # Makeup
        'makeup_style': 'Glamorous & Statement',
        'makeup_tip': 'Go bold with shimmer and shine. Dramatic eyes and glossy lips are your signature.',
        'best_makeup_colors': ['Gold', 'Bronze', 'Amber', 'Purple'],

        # Wellness
        'wellness_practice': 'Performance-based activities like dance or theater. Sunshine and vitamin D.',
        'self_care_ritual': 'Hair care and mane maintenance',
        'fragrance_notes': ['Orange Blossom', 'Amber', 'Frankincense', 'Honey'],

        # Wardrobe
        'wardrobe_colors': ['Gold', 'Orange', 'Purple', 'Red'],
        'style_personality': 'Bold, luxurious, and attention-grabbing',
    },

    'Virgo': {
        'symbol': '♍',
        'element': 'Earth',
        'ruling_planet': 'Mercury',
        'color': '#73C6B6',
        'secondary_color': '#48C9B0',
        'power_color': 'Green',
        'energy_type': 'Precise & Pure',
        'today_focus': 'Clean & Refined',

        # Skincare
        'skincare_focus': 'Clinical & Effective',
        'skincare_tip': 'Virgo appreciates clean, science-backed ingredients. A detailed routine suits you perfectly.',
        'key_ingredients': ['Salicylic Acid', 'Retinol', 'Niacinamide', 'Hyaluronic Acid', 'Vitamin E', 'Tea Tree'],
        'best_skincare_time': 'Consistent routine morning & night',

        # Makeup
        'makeup_style': 'Natural & Perfected',
        'makeup_tip': 'Flawless, barely-there makeup. Focus on perfect skin and subtle enhancement.',
        'best_makeup_colors': ['Nude', 'Taupe', 'Sage', 'Brown'],

        # Wellness
        'wellness_practice': 'Pilates, organized fitness plans, or nature hikes. Structure and cleanliness matter.',
        'self_care_ritual': 'Detailed skincare routine',
        'fragrance_notes': ['Lavender', 'Chamomile', 'Green Tea', 'Bergamot'],

        # Wardrobe
        'wardrobe_colors': ['Green', 'White', 'Navy', 'Earth Tones'],
        'style_personality': 'Clean, minimal, and polished',
    },

    'Libra': {
        'symbol': '♎',
        'element': 'Air',
        'ruling_planet': 'Venus',
        'color': '#E8DAEF',
        'secondary_color': '#D7BDE2',
        'power_color': 'Pink',
        'energy_type': 'Balanced & Harmonious',
        'today_focus': 'Beauty & Balance',

        # Skincare
        'skincare_focus': 'Balance & Harmony',
        'skincare_tip': 'Libra seeks the perfect balance. Use products that maintain equilibrium and symmetry.',
        'key_ingredients': ['Rose', 'Hyaluronic Acid', 'Vitamin E', 'Squalane', 'Glycerin', 'Jojoba Oil'],
        'best_skincare_time': 'Morning & evening (balance)',

        # Makeup
        'makeup_style': 'Balanced & Beautiful',
        'makeup_tip': 'Symmetry is key! Perfectly balanced features with soft, romantic colors.',
        'best_makeup_colors': ['Pink', 'Rose', 'Mauve', 'Champagne'],

        # Wellness
        'wellness_practice': 'Yoga, tai chi, or partner activities. Focus on balance and beauty.',
        'self_care_ritual': 'Aesthetic self-care in beautiful surroundings',
        'fragrance_notes': ['Rose', 'Lily', 'Vanilla', 'Peony'],

        # Wardrobe
        'wardrobe_colors': ['Pink', 'Light Blue', 'Lavender', 'White'],
        'style_personality': 'Romantic, balanced, and elegant',
    },

    'Scorpio': {
        'symbol': '♏',
        'element': 'Water',
        'ruling_planet': 'Pluto',
        'color': '#943126',
        'secondary_color': '#7B241C',
        'power_color': 'Burgundy',
        'energy_type': 'Intense & Transformative',
        'today_focus': 'Deep Transformation',

        # Skincare
        'skincare_focus': 'Transformative & Deep',
        'skincare_tip': 'Scorpio loves transformation. Embrace powerful actives and deep treatments.',
        'key_ingredients': ['Retinol', 'AHA/BHA', 'Bakuchiol', 'Peptides', 'Vitamin C', 'Charcoal'],
        'best_skincare_time': 'Night (mystery and transformation)',

        # Makeup
        'makeup_style': 'Dramatic & Mysterious',
        'makeup_tip': 'Smoky eyes and dark lips are your power look. Embrace intensity and mystery.',
        'best_makeup_colors': ['Burgundy', 'Black', 'Deep Purple', 'Crimson'],

        # Wellness
        'wellness_practice': 'Transformative practices like hot yoga, deep meditation, or tantric practices.',
        'self_care_ritual': 'Deep cleansing mask ritual',
        'fragrance_notes': ['Oud', 'Musk', 'Patchouli', 'Black Orchid'],

        # Wardrobe
        'wardrobe_colors': ['Burgundy', 'Black', 'Deep Red', 'Purple'],
        'style_personality': 'Mysterious, powerful, and seductive',
    },

    'Sagittarius': {
        'symbol': '♐',
        'element': 'Fire',
        'ruling_planet': 'Jupiter',
        'color': '#8E44AD',
        'secondary_color': '#7D3C98',
        'power_color': 'Purple',
        'energy_type': 'Adventurous & Optimistic',
        'today_focus': 'Exploration & Joy',

        # Skincare
        'skincare_focus': 'Protection & Adventure',
        'skincare_tip': 'Sagittarius needs SPF and on-the-go products! Protect your adventurous spirit.',
        'key_ingredients': ['SPF', 'Antioxidants', 'Vitamin C', 'Green Tea', 'Niacinamide', 'Aloe'],
        'best_skincare_time': 'Morning (prep for adventure)',

        # Makeup
        'makeup_style': 'Natural & Free-Spirited',
        'makeup_tip': 'Keep it simple and travel-friendly. Sun-kissed looks and bold mascara.',
        'best_makeup_colors': ['Purple', 'Bronze', 'Terracotta', 'Teal'],

        # Wellness
        'wellness_practice': 'Outdoor adventures, hiking, travel yoga, or horseback riding.',
        'self_care_ritual': 'Outdoor meditation or sunrise practice',
        'fragrance_notes': ['Sage', 'Cedar', 'Citrus', 'Vetiver'],

        # Wardrobe
        'wardrobe_colors': ['Purple', 'Blue', 'Turquoise', 'Earth Tones'],
        'style_personality': 'Casual, bohemian, and adventurous',
    },

    'Capricorn': {
        'symbol': '♑',
        'element': 'Earth',
        'ruling_planet': 'Saturn',
        'color': '#34495E',
        'secondary_color': '#2C3E50',
        'power_color': 'Black',
        'energy_type': 'Disciplined & Ambitious',
        'today_focus': 'Structure & Excellence',

        # Skincare
        'skincare_focus': 'Anti-Aging & Structured',
        'skincare_tip': 'Capricorn values long-term results. Invest in quality anti-aging products.',
        'key_ingredients': ['Retinol', 'Peptides', 'Vitamin C', 'Hyaluronic Acid', 'Ceramides', 'Collagen'],
        'best_skincare_time': 'Consistent schedule (discipline)',

        # Makeup
        'makeup_style': 'Professional & Timeless',
        'makeup_tip': 'Classic, professional looks that mean business. Quality products that last.',
        'best_makeup_colors': ['Black', 'Brown', 'Gray', 'Wine'],

        # Wellness
        'wellness_practice': 'Structured workouts, mountain climbing, or goal-oriented fitness plans.',
        'self_care_ritual': 'Sunday planning and self-care prep',
        'fragrance_notes': ['Vetiver', 'Oakmoss', 'Leather', 'Pine'],

        # Wardrobe
        'wardrobe_colors': ['Black', 'Gray', 'Navy', 'Brown'],
        'style_personality': 'Professional, classic, and refined',
    },

    'Aquarius': {
        'symbol': '♒',
        'element': 'Air',
        'ruling_planet': 'Uranus',
        'color': '#3498DB',
        'secondary_color': '#2E86C1',
        'power_color': 'Electric Blue',
        'energy_type': 'Innovative & Unique',
        'today_focus': 'Innovation & Individuality',

        # Skincare
        'skincare_focus': 'Innovative & Tech',
        'skincare_tip': 'Aquarius loves innovation! Try cutting-edge ingredients and beauty tech.',
        'key_ingredients': ['Blue Tansy', 'Bakuchiol', 'Probiotics', 'Copper Peptides', 'CBD', 'Adaptogens'],
        'best_skincare_time': 'Experimental timing',

        # Makeup
        'makeup_style': 'Unconventional & Futuristic',
        'makeup_tip': 'Dare to be different! Metallic finishes, unusual colors, and avant-garde looks.',
        'best_makeup_colors': ['Electric Blue', 'Silver', 'Holographic', 'Neon'],

        # Wellness
        'wellness_practice': 'Group fitness, humanitarian work, or tech-enabled wellness.',
        'self_care_ritual': 'Community care and social connection',
        'fragrance_notes': ['Aquatic', 'Ozone', 'Neroli', 'White Tea'],

        # Wardrobe
        'wardrobe_colors': ['Electric Blue', 'Silver', 'White', 'Metallic'],
        'style_personality': 'Unique, futuristic, and unconventional',
    },

    'Pisces': {
        'symbol': '♓',
        'element': 'Water',
        'ruling_planet': 'Neptune',
        'color': '#A569BD',
        'secondary_color': '#9B59B6',
        'power_color': 'Lavender',
        'energy_type': 'Dreamy & Intuitive',
        'today_focus': 'Imagination & Spirituality',

        # Skincare
        'skincare_focus': 'Ethereal & Soothing',
        'skincare_tip': 'Pisces needs dreamy, spa-like products. Embrace aromatherapy and gentle formulas.',
        'key_ingredients': ['Lavender', 'Rose Water', 'Marine Extracts', 'Hyaluronic Acid', 'Chamomile', 'Pearl'],
        'best_skincare_time': 'Before bed (dreamtime)',

        # Makeup
        'makeup_style': 'Ethereal & Artistic',
        'makeup_tip': 'Soft, dreamy looks with shimmer and iridescence. Think mermaid vibes.',
        'best_makeup_colors': ['Lavender', 'Aqua', 'Pearl', 'Iridescent'],

        # Wellness
        'wellness_practice': 'Swimming, water meditation, sound healing, or artistic expression.',
        'self_care_ritual': 'Bath meditation with crystals',
        'fragrance_notes': ['Lotus', 'Sea Breeze', 'Violet', 'Jasmine'],

        # Wardrobe
        'wardrobe_colors': ['Lavender', 'Sea Green', 'Purple', 'White'],
        'style_personality': 'Flowing, artistic, and dreamy',
    },
}
