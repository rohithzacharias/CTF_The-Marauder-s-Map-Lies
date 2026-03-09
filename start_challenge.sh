#!/bin/bash

# 🧙 The Marauder's Map - Quick Start Script

echo "============================================================"
echo "🧙 THE MARAUDER'S MAP LIES - Quick Start"
echo "============================================================"
echo ""

# Check if image exists
if [ ! -f "marauders_map.png" ]; then
    echo "📦 Challenge image not found. Generating..."
    python3 generate_challenge.py
    echo ""
else
    echo "✅ Challenge image found: marauders_map.png"
    echo ""
fi

# Verify the challenge
echo "🔍 Verifying challenge integrity..."
python3 verify_challenge.py
echo ""

# Check if server is already running
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null ; then
    echo "⚠️  Server already running on port 8000"
    echo ""
    echo "🌐 Access the challenge at:"
    echo "   http://localhost:8000"
    echo ""
else
    echo "🚀 Starting web server on port 8000..."
    echo ""
    echo "🌐 Access the challenge at:"
    echo "   http://localhost:8000"
    echo ""
    echo "📋 Press Ctrl+C to stop the server"
    echo ""
    echo "============================================================"
    echo ""
    
    # Start the server
    python3 -m http.server 8000
fi
