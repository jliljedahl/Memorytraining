# Memory Training - Number to Image System

A web application to help you master the number-image memory technique by training your associations between numbers 00-99 and memorable mental images.

## What is the Number-Image System?

This is a powerful memorization technique where you associate each number from 00 to 99 with a unique, vivid mental image. Once mastered, you can memorize long sequences of numbers (phone numbers, pi, speed of light, etc.) by converting them into a story of images.

## Features

- **Setup**: Add text descriptions of your mental images for each number (00-99)
- **Training Drills**: Practice with two modes:
  - Number → Image: See a number, recall the image
  - Image → Number: See an image description, recall the number
- **Progress Tracking**: Monitor your accuracy and improvement over time
- **Auto-save**: Your image associations are saved automatically as you type

## Installation

1. Install Python 3.7 or higher

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

Start the application:
```bash
python app.py
```

Open your browser and navigate to:
```
http://localhost:5000
```

## How to Use

### Step 1: Setup Your Images

1. Click "Setup Images"
2. Enter a text description for each number (00-99)
   - Example: 00 → "Oreos", 42 → "Rain", 99 → "Pipe"
3. Changes save automatically as you type
4. Press Enter to move to the next number

### Step 2: Train

1. Click "Train" to start a practice session
2. Choose your training mode:
   - **Number → Image**: You'll see a number and type the image
   - **Image → Number**: You'll see an image description and type the number
3. Complete 10 questions per session
4. Review your accuracy at the end

### Step 3: Track Progress

1. Click "Statistics" to view your training history
2. See your average accuracy and recent sessions
3. Monitor your improvement over time

## Tips for Success

- Use vivid, memorable images that are meaningful to you
- Keep image descriptions short and simple
- Practice daily for best results
- Mix between both training modes
- Aim for 100% accuracy before adding more numbers

## Data Storage

All data is stored locally in JSON files in the `data/` directory:
- `images.json`: Your number-image associations
- `progress.json`: Your training history and statistics

## Example Number System

Here are some common approaches:

- **Major System**: Based on phonetic sounds
  - 00: S-S sounds → "Sauce", "OSes"
  - 42: R-N sounds → "Rain", "Ruin"

- **Personal System**: Use whatever images are most memorable to you
  - 00: "Eyeglasses" (looks like 00)
  - 11: "Skis" (looks like 11)
  - 99: "Balloons" (looks like 99)

Choose what works best for you!

## License

This project is open source and available for personal use.
