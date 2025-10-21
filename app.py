from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os
import random
from datetime import datetime

app = Flask(__name__)

DATA_DIR = 'data'
IMAGES_FILE = os.path.join(DATA_DIR, 'images.json')
PROGRESS_FILE = os.path.join(DATA_DIR, 'progress.json')


def load_images():
    """Load number-image associations from JSON file."""
    if os.path.exists(IMAGES_FILE):
        with open(IMAGES_FILE, 'r') as f:
            return json.load(f)
    return {}


def save_images(images):
    """Save number-image associations to JSON file."""
    with open(IMAGES_FILE, 'w') as f:
        json.dump(images, f, indent=2)


def load_progress():
    """Load training progress from JSON file."""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r') as f:
            return json.load(f)
    return {"total_sessions": 0, "last_session_date": None, "history": []}


def save_progress(progress):
    """Save training progress to JSON file."""
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(progress, f, indent=2)


@app.route('/')
def index():
    """Home page."""
    images = load_images()
    progress = load_progress()
    total_images = len(images)

    return render_template('index.html',
                         total_images=total_images,
                         progress=progress)


@app.route('/setup')
def setup():
    """Setup page for adding/editing images."""
    images = load_images()

    # Generate all numbers 00-99 if not in images
    all_numbers = []
    for i in range(100):
        num = f"{i:02d}"
        all_numbers.append({
            'number': num,
            'image': images.get(num, '')
        })

    return render_template('setup.html', numbers=all_numbers)


@app.route('/api/save-image', methods=['POST'])
def save_image():
    """API endpoint to save a number-image association."""
    data = request.json
    number = data.get('number')
    image = data.get('image')

    if number is None or image is None:
        return jsonify({'error': 'Missing number or image'}), 400

    images = load_images()
    images[number] = image
    save_images(images)

    return jsonify({'success': True})


@app.route('/api/delete-image', methods=['POST'])
def delete_image():
    """API endpoint to delete a number-image association."""
    data = request.json
    number = data.get('number')

    if number is None:
        return jsonify({'error': 'Missing number'}), 400

    images = load_images()
    if number in images:
        del images[number]
        save_images(images)

    return jsonify({'success': True})


@app.route('/train')
def train():
    """Training drill page."""
    images = load_images()

    if len(images) == 0:
        return redirect(url_for('setup'))

    return render_template('train.html')


@app.route('/api/get-question', methods=['GET'])
def get_question():
    """API endpoint to get a random training question."""
    images = load_images()

    if len(images) == 0:
        return jsonify({'error': 'No images configured'}), 400

    mode = request.args.get('mode', 'number_to_image')

    # Get a random number that has an image
    numbers = list(images.keys())
    number = random.choice(numbers)
    image = images[number]

    if mode == 'number_to_image':
        # Show number, ask for image
        question = {
            'type': 'number_to_image',
            'number': number,
            'correct_answer': image
        }
    else:
        # Show image, ask for number
        question = {
            'type': 'image_to_number',
            'image': image,
            'correct_answer': number
        }

    return jsonify(question)


@app.route('/api/check-answer', methods=['POST'])
def check_answer():
    """API endpoint to check if an answer is correct."""
    data = request.json
    user_answer = data.get('answer', '').strip().lower()
    correct_answer = data.get('correct_answer', '').strip().lower()

    is_correct = user_answer == correct_answer

    return jsonify({
        'correct': is_correct,
        'correct_answer': data.get('correct_answer')
    })


@app.route('/api/save-session', methods=['POST'])
def save_session():
    """API endpoint to save training session results."""
    data = request.json

    progress = load_progress()
    progress['total_sessions'] += 1
    progress['last_session_date'] = datetime.now().isoformat()

    # Initialize records if not exists
    if 'records' not in progress:
        progress['records'] = {}

    session_data = {
        'date': datetime.now().isoformat(),
        'correct': data.get('correct', 0),
        'total': data.get('total', 0),
        'accuracy': data.get('accuracy', 0),
        'time': data.get('time', 0),
        'mode': data.get('mode', 'number_to_image')
    }

    progress['history'].append(session_data)

    # Check if this is a new record
    # Records are tracked by combination of: total questions, mode, and perfect score
    is_record = False
    accuracy = session_data['accuracy']
    total = session_data['total']
    time = session_data['time']
    mode = session_data['mode']

    # Only track records for perfect scores (100%)
    if accuracy == 100:
        record_key = f"{total}q_{mode}"

        if record_key not in progress['records']:
            # First perfect score for this category
            progress['records'][record_key] = {
                'time': time,
                'date': session_data['date'],
                'total': total,
                'mode': mode
            }
            is_record = True
        elif time < progress['records'][record_key]['time']:
            # New best time for this category
            progress['records'][record_key] = {
                'time': time,
                'date': session_data['date'],
                'total': total,
                'mode': mode
            }
            is_record = True

    save_progress(progress)

    return jsonify({
        'success': True,
        'is_record': is_record
    })


@app.route('/stats')
def stats():
    """Statistics page showing training progress."""
    progress = load_progress()
    images = load_images()

    return render_template('stats.html',
                         progress=progress,
                         total_images=len(images))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
