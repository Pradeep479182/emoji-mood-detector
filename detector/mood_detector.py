import re
import emoji

class MoodDetector:
    def __init__(self):
        self.mood_keywords = {
            'happy': ['happy', 'joy', 'great', 'awesome', 'wonderful', 'excellent', 'good', 'amazing', 'fantastic', 'love'],
            'sad': ['sad', 'unhappy', 'depressed', 'down', 'terrible', 'awful', 'bad', 'miserable', 'disappointed'],
            'angry': ['angry', 'mad', 'furious', 'hate', 'annoyed', 'frustrated', 'irritated', 'rage'],
            'love': ['love', 'adore', 'cherish', 'heart', 'dear', 'sweetheart', 'darling', 'affection'],
            'excited': ['excited', 'amazing', 'wow', 'incredible', 'awesome', 'yay', 'hooray', 'thrilled'],
            'funny': ['lol', 'haha', 'funny', 'hilarious', 'lmao', 'rofl', 'laugh'],
            'neutral': ['okay', 'fine', 'alright', 'whatever', 'meh']
        }
        
        self.emoji_moods = {
            '😊': 'happy', '😃': 'happy', '😄': 'happy', '🙂': 'happy', '☺️': 'happy', '😁': 'happy',
            '😢': 'sad', '😭': 'sad', '😞': 'sad', '☹️': 'sad', '😔': 'sad', '😿': 'sad',
            '😡': 'angry', '😠': 'angry', '🤬': 'angry', '💢': 'angry', '😤': 'angry',
            '❤️': 'love', '💕': 'love', '💖': 'love', '💗': 'love', '😍': 'love', '🥰': 'love', '💘': 'love',
            '🎉': 'excited', '🎊': 'excited', '🥳': 'excited', '🎈': 'excited', '✨': 'excited',
            '😂': 'funny', '🤣': 'funny', '😆': 'funny',
            '😐': 'neutral', '😑': 'neutral', '😶': 'neutral'
        }

    def extract_emojis(self, text):
        return [c for c in text if c in emoji.EMOJI_DATA]

    def detect_mood(self, text):
        text_lower = text.lower()
        emojis_found = self.extract_emojis(text)
        
        mood_scores = {
            'happy': 0,
            'sad': 0,
            'angry': 0,
            'love': 0,
            'excited': 0,
            'funny': 0,
            'neutral': 0
        }
        
        # Analyze emojis
        for emoji_char in emojis_found:
            if emoji_char in self.emoji_moods:
                mood = self.emoji_moods[emoji_char]
                mood_scores[mood] += 2
        
        # Analyze text keywords
        for mood, keywords in self.mood_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    mood_scores[mood] += 1
        
        # Determine primary mood
        if all(score == 0 for score in mood_scores.values()):
            mood_scores['neutral'] = 1
        
        primary_mood = max(mood_scores, key=mood_scores.get)
        total_score = sum(mood_scores.values())
        confidence = round((mood_scores[primary_mood] / total_score) * 100) if total_score > 0 else 50
        
        mood_descriptions = {
            'happy': 'You seem joyful and positive!',
            'sad': 'There\'s some sadness in your message',
            'angry': 'You appear frustrated or angry',
            'love': 'Love and affection detected!',
            'excited': 'You\'re feeling excited and energetic!',
            'neutral': 'You seem calm and neutral',
            'funny': 'Something made you laugh!'
        }
        
        return {
            'primaryMood': primary_mood,
            'confidence': confidence,
            'description': mood_descriptions[primary_mood],
            'emojis': emojis_found,
            'breakdown': mood_scores
        }