from flask import Flask, render_template, request, jsonify
from detector.mood_detector import MoodDetector

app = Flask(__name__)
detector = MoodDetector()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect_mood():
    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    result = detector.detect_mood(text)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)