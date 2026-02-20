#!/bin/bash
# Run the PostCare server

cd "$(dirname "$0")"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate
echo "Installing dependencies..."
pip install -q -r requirements.txt

if [ ! -f ".env" ]; then
    echo "⚠️  No .env file. Copy .env.example to .env and add your API keys."
    echo "   For testing without Twilio, the app will still run (SMS will fail gracefully)."
fi

echo ""
echo "💬 Starting PostCare..."
echo "   Dashboard: http://localhost:8000"
echo "   API Docs:  http://localhost:8000/docs"
echo ""

python main.py
