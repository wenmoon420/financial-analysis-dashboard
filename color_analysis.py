"""
Color analysis module for seasonal color theory and personalized recommendations.
Based on the 4-season color analysis system.
"""


# Comprehensive color season data
COLOR_SEASONS = {
    'Spring': {
        'description': 'Warm, bright, and clear colors that mirror the freshness of spring',
        'undertone': 'Warm',
        'characteristics': {
            'skin': 'Warm peachy or golden undertones, may have freckles',
            'hair': 'Warm blonde, strawberry blonde, warm auburn, or light golden brown',
            'eyes': 'Light blue, green, topaz, or light warm brown',
            'overall': 'Fresh, youthful, warm, and bright appearance'
        },

        # Color palettes
        'best_colors': [
            '#FFD700',  # Gold
            '#FF6B6B',  # Coral Red
            '#FFB6C1',  # Light Pink
            '#98D8C8',  # Turquoise
            '#F7DC6F',  # Warm Yellow
            '#F8B88B',  # Peach
            '#B4E7CE',  # Mint Green
            '#DDA15E',  # Camel
            '#E8F3D6',  # Ivory
            '#87CEEB',  # Clear Blue
        ],

        'avoid_colors': [
            '#000000',  # Pure Black
            '#FFFFFF',  # Pure White
            '#800020',  # Burgundy
            '#4A4A4A',  # Charcoal
        ],

        # Makeup recommendations
        'foundation': 'Warm, peachy, or golden beige tones',
        'blush': ['Coral', 'Peach', 'Warm Pink', 'Apricot'],
        'lipstick': ['Coral', 'Peach', 'Salmon', 'Clear Red', 'Warm Pink'],
        'eyeshadow': ['Gold', 'Peach', 'Turquoise', 'Warm Brown', 'Light Green'],
        'eyeliner': ['Brown', 'Teal', 'Bronze'],
        'metals': ['Gold', 'Copper', 'Bronze'],

        # Wardrobe
        'neutrals': ['Camel', 'Warm Beige', 'Ivory', 'Golden Brown', 'Light Navy'],
        'accent_colors': ['Coral', 'Turquoise', 'Golden Yellow', 'Warm Pink', 'Orange Red'],
        'patterns': 'Clear, bright patterns with warm undertones',

        # Hair color recommendations
        'hair_colors': ['Golden Blonde', 'Strawberry Blonde', 'Warm Auburn', 'Honey Brown', 'Copper'],

        # Style tips
        'style_tips': [
            'Choose fabrics with sheen and texture',
            'Embrace bright, clear colors',
            'Gold jewelry enhances your warmth',
            'Avoid heavy, dark colors that overwhelm your brightness',
        ],
    },

    'Summer': {
        'description': 'Cool, soft, and muted colors inspired by a hazy summer day',
        'undertone': 'Cool',
        'characteristics': {
            'skin': 'Cool pink or blue undertones, delicate complexion',
            'hair': 'Ash blonde, ash brown, rose brown, or soft gray',
            'eyes': 'Soft blue, gray-blue, hazel, or soft brown',
            'overall': 'Soft, elegant, gentle, and refined appearance'
        },

        # Color palettes
        'best_colors': [
            '#B4A7D6',  # Soft Lavender
            '#D8BFD8',  # Mauve
            '#B0C4DE',  # Powder Blue
            '#FFB6C1',  # Soft Pink
            '#E6E6FA',  # Lavender
            '#FADADD',  # Light Rose
            '#C0C0C0',  # Soft Gray
            '#87CEEB',  # Sky Blue
            '#DDA0DD',  # Plum
            '#F0E68C',  # Soft Yellow
        ],

        'avoid_colors': [
            '#000000',  # Black
            '#FF4500',  # Orange Red
            '#FFD700',  # Bright Gold
            '#8B4513',  # Warm Brown
        ],

        # Makeup recommendations
        'foundation': 'Cool, pink, or neutral beige tones',
        'blush': ['Rose', 'Soft Pink', 'Mauve', 'Berry'],
        'lipstick': ['Rose', 'Mauve', 'Soft Berry', 'Cool Pink', 'Plum'],
        'eyeshadow': ['Lavender', 'Soft Gray', 'Rose', 'Taupe', 'Powder Blue'],
        'eyeliner': ['Navy', 'Soft Black', 'Plum', 'Gray'],
        'metals': ['Silver', 'Platinum', 'White Gold'],

        # Wardrobe
        'neutrals': ['Soft White', 'Gray', 'Navy', 'Taupe', 'Cocoa'],
        'accent_colors': ['Rose', 'Lavender', 'Soft Blue', 'Mauve', 'Berry'],
        'patterns': 'Soft, blended patterns with cool undertones',

        # Hair color recommendations
        'hair_colors': ['Ash Blonde', 'Ash Brown', 'Rose Brown', 'Platinum', 'Cool Gray'],

        # Style tips
        'style_tips': [
            'Choose soft, flowing fabrics',
            'Embrace muted, elegant colors',
            'Silver jewelry complements your cool tones',
            'Avoid harsh, bright colors',
        ],
    },

    'Autumn': {
        'description': 'Warm, rich, and earthy colors like autumn leaves',
        'undertone': 'Warm',
        'characteristics': {
            'skin': 'Golden, warm beige, or bronze undertones',
            'hair': 'Red, auburn, golden brown, or warm dark brown',
            'eyes': 'Warm brown, hazel, green, or topaz',
            'overall': 'Rich, warm, and earthy appearance'
        },

        # Color palettes
        'best_colors': [
            '#8B4513',  # Warm Brown
            '#D2691E',  # Rust
            '#CD853F',  # Bronze
            '#6B8E23',  # Olive Green
            '#B8860B',  # Dark Gold
            '#BC8F8F',  # Warm Taupe
            '#FF8C00',  # Pumpkin
            '#800000',  # Warm Burgundy
            '#2F4F4F',  # Forest Green
            '#F4A460',  # Terracotta
        ],

        'avoid_colors': [
            '#000000',  # Pure Black
            '#FF1493',  # Hot Pink
            '#E6E6FA',  # Pastel Lavender
            '#00FFFF',  # Bright Cyan
        ],

        # Makeup recommendations
        'foundation': 'Golden, warm beige, or bronze tones',
        'blush': ['Terracotta', 'Warm Bronze', 'Peach', 'Warm Coral'],
        'lipstick': ['Terracotta', 'Warm Red', 'Bronze', 'Rust', 'Warm Berry'],
        'eyeshadow': ['Bronze', 'Olive', 'Warm Brown', 'Gold', 'Terracotta'],
        'eyeliner': ['Brown', 'Bronze', 'Forest Green', 'Burgundy'],
        'metals': ['Gold', 'Bronze', 'Copper', 'Brass'],

        # Wardrobe
        'neutrals': ['Warm Brown', 'Camel', 'Olive', 'Cream', 'Bronze'],
        'accent_colors': ['Rust', 'Terracotta', 'Forest Green', 'Warm Burgundy', 'Gold'],
        'patterns': 'Rich, earthy patterns with warm undertones',

        # Hair color recommendations
        'hair_colors': ['Auburn', 'Copper', 'Golden Brown', 'Warm Red', 'Chestnut'],

        # Style tips
        'style_tips': [
            'Choose rich, textured fabrics like suede and leather',
            'Embrace earthy, warm colors',
            'Gold and bronze jewelry enhance your warmth',
            'Avoid icy or pastel colors',
        ],
    },

    'Winter': {
        'description': 'Cool, clear, and contrasting colors like a winter landscape',
        'undertone': 'Cool',
        'characteristics': {
            'skin': 'Cool pink or blue undertones, may have high contrast',
            'hair': 'Dark brown, black, platinum, or silver',
            'eyes': 'Deep blue, cool brown, black, or bright blue/green',
            'overall': 'High contrast, cool, and striking appearance'
        },

        # Color palettes
        'best_colors': [
            '#000000',  # True Black
            '#FFFFFF',  # Pure White
            '#0000FF',  # True Blue
            '#FF0000',  # True Red
            '#800080',  # Purple
            '#FF1493',  # Hot Pink
            '#00FFFF',  # Icy Blue
            '#4B0082',  # Indigo
            '#C0C0C0',  # Cool Gray
            '#8B008B',  # Magenta
        ],

        'avoid_colors': [
            '#DDA15E',  # Camel
            '#FF8C00',  # Orange
            '#F4A460',  # Warm Terracotta
            '#D2691E',  # Rust
        ],

        # Makeup recommendations
        'foundation': 'Cool pink, neutral, or deep tones',
        'blush': ['Cool Pink', 'Berry', 'Fuchsia', 'Wine'],
        'lipstick': ['True Red', 'Berry', 'Plum', 'Hot Pink', 'Wine'],
        'eyeshadow': ['Icy Blue', 'Purple', 'Silver', 'Black', 'Charcoal'],
        'eyeliner': ['Black', 'Navy', 'Purple', 'Charcoal'],
        'metals': ['Silver', 'Platinum', 'White Gold'],

        # Wardrobe
        'neutrals': ['Black', 'White', 'Navy', 'Charcoal', 'Icy Gray'],
        'accent_colors': ['True Red', 'Purple', 'Icy Blue', 'Hot Pink', 'Emerald'],
        'patterns': 'High contrast, bold patterns with cool undertones',

        # Hair color recommendations
        'hair_colors': ['Jet Black', 'Platinum Blonde', 'Cool Brown', 'Blue Black', 'Silver'],

        # Style tips
        'style_tips': [
            'Choose bold, high-contrast combinations',
            'Embrace jewel tones and icy colors',
            'Silver jewelry enhances your cool tones',
            'Avoid warm, muted earth tones',
        ],
    },
}


def get_color_recommendations(season, category='all'):
    """
    Get color recommendations for a specific season.

    Args:
        season: Color season (Spring, Summer, Autumn, Winter)
        category: Specific category (makeup, wardrobe, etc.) or 'all'

    Returns:
        dict: Color recommendations
    """
    if season not in COLOR_SEASONS:
        return {}

    season_data = COLOR_SEASONS[season]

    if category == 'all':
        return season_data
    elif category in season_data:
        return {category: season_data[category]}
    else:
        return {}


def determine_season_quiz():
    """
    Questions to help determine color season.
    Returns a list of questions for interactive quiz.
    """
    questions = [
        {
            'question': 'What is your natural hair color?',
            'options': {
                'Golden blonde, strawberry blonde, or warm auburn': {'Spring': 2, 'Autumn': 1},
                'Ash blonde, ash brown, or rose brown': {'Summer': 2, 'Winter': 1},
                'Red, auburn, or golden brown': {'Autumn': 2, 'Spring': 1},
                'Dark brown, black, or platinum': {'Winter': 2, 'Summer': 1},
            }
        },
        {
            'question': 'What is your eye color?',
            'options': {
                'Light blue, green, or light warm brown': {'Spring': 2},
                'Soft blue, gray-blue, or soft brown': {'Summer': 2},
                'Warm brown, hazel, or green': {'Autumn': 2},
                'Deep blue, cool brown, or black': {'Winter': 2},
            }
        },
        {
            'question': 'How would you describe your skin tone?',
            'options': {
                'Warm peachy or golden undertones, may have freckles': {'Spring': 2},
                'Cool pink or blue undertones, delicate': {'Summer': 2, 'Winter': 1},
                'Golden, warm beige, or bronze': {'Autumn': 2},
                'Cool with high contrast': {'Winter': 2},
            }
        },
        {
            'question': 'Which jewelry looks best on you?',
            'options': {
                'Gold, copper, or bronze': {'Spring': 2, 'Autumn': 2},
                'Silver, platinum, or white gold': {'Summer': 2, 'Winter': 2},
            }
        },
        {
            'question': 'Which color makes you look most vibrant?',
            'options': {
                'Coral, peach, or turquoise': {'Spring': 3},
                'Rose, lavender, or soft blue': {'Summer': 3},
                'Rust, olive, or terracotta': {'Autumn': 3},
                'True red, purple, or icy blue': {'Winter': 3},
            }
        },
        {
            'question': 'How do you look in pure black?',
            'options': {
                'It washes me out': {'Spring': 2, 'Summer': 1},
                'It\'s okay but not my best': {'Autumn': 2},
                'I look amazing!': {'Winter': 3},
            }
        },
    ]

    return questions


def calculate_season_score(answers):
    """
    Calculate which season based on quiz answers.

    Args:
        answers: List of selected options

    Returns:
        str: Determined season
    """
    scores = {'Spring': 0, 'Summer': 0, 'Autumn': 0, 'Winter': 0}
    questions = determine_season_quiz()

    for i, answer in enumerate(answers):
        if i < len(questions):
            option_scores = questions[i]['options'].get(answer, {})
            for season, points in option_scores.items():
                scores[season] += points

    # Return season with highest score
    return max(scores, key=scores.get)
