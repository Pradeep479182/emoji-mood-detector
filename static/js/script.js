async function detectMood() {
    const textInput = document.getElementById('textInput');
    const text = textInput.value.trim();
    
    if (!text) {
        showError('Please enter some text!');
        return;
    }
    
    hideResults();
    hideError();
    showLoading();
    
    try {
        const response = await fetch('/detect', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text: text })
        });
        
        if (!response.ok) {
            throw new Error('Failed to analyze mood');
        }
        
        const result = await response.json();
        displayResults(result);
        
    } catch (error) {
        showError('Error analyzing mood. Please try again!');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
}

function displayResults(result) {
    const moodEmojis = {
        'happy': '😊',
        'sad': '😢',
        'angry': '😡',
        'love': '❤️',
        'excited': '🎉',
        'neutral': '😐',
        'funny': '😂'
    };
    
    // Display primary mood
    document.getElementById('moodEmoji').textContent = moodEmojis[result.primaryMood] || '😊';
    document.getElementById('primaryMood').textContent = result.primaryMood;
    document.getElementById('moodDescription').textContent = result.description;
    
    // Display confidence
    const confidenceFill = document.getElementById('confidenceFill');
    confidenceFill.style.width = '0%';
    setTimeout(() => {
        confidenceFill.style.width = result.confidence + '%';
        confidenceFill.textContent = result.confidence + '%';
    }, 100);
    
    document.getElementById('confidenceValue').textContent = result.confidence;
    
    // Display detected emojis
    const emojiList = document.getElementById('emojiList');
    emojiList.innerHTML = '';
    if (result.emojis && result.emojis.length > 0) {
        result.emojis.forEach(emoji => {
            const emojiSpan = document.createElement('span');
            emojiSpan.className = 'emoji-item';
            emojiSpan.textContent = emoji;
            emojiList.appendChild(emojiSpan);
        });
    } else {
        emojiList.innerHTML = 'No emojis detected';
    }
    
    // Display mood breakdown
    const moodList = document.getElementById('moodList');
    moodList.innerHTML = '';
    const sortedMoods = Object.entries(result.breakdown)
        .filter(([mood, score]) => score > 0)
        .sort(([, a], [, b]) => b - a);
    
    sortedMoods.forEach(([mood, score]) => {
        const moodDiv = document.createElement('div');
        moodDiv.className = 'mood-item';
        moodDiv.innerHTML = `
            ${moodEmojis[mood]} ${mood}
            ${score}
        `;
        moodList.appendChild(moodDiv);
    });
    
    showResults();
}

function showResults() {
    document.getElementById('results').classList.remove('hidden');
}

function hideResults() {
    document.getElementById('results').classList.add('hidden');
}

function showLoading() {
    document.getElementById('loading').classList.remove('hidden');
}

function hideLoading() {
    document.getElementById('loading').classList.add('hidden');
}

function showError(message) {
    const errorDiv = document.getElementById('error');
    errorDiv.textContent = message;
    errorDiv.classList.remove('hidden');
}

function hideError() {
    document.getElementById('error').classList.add('hidden');
}

// Allow Enter key to submit (Shift+Enter for new line)
document.getElementById('textInput').addEventListener('keydown', function(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        detectMood();
    }
});