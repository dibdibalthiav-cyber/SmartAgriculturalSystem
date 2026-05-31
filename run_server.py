"""
run_server.py
Entry point — starts the SmartAgri IoT WebSocket server.
Usage: python run_server.py
"""

import asyncio
from iot_server.server import main

if __name__ == '__main__':
    print("=" * 60)
    print("  SmartAgri IoT WebSocket System")
    print("  Activity: Real-Time IoT Monitoring Using WebSocket")
    print("=" * 60)
    asyncio.run(main())
