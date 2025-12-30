#!/usr/bin/env python3
"""
Script simples para testar execução em Docker
"""
import sys
import platform
from datetime import datetime

def main():
    print("=" * 50)
    print("🐳 Hello from Docker!")
    print("=" * 50)
    print(f"Python version: {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    print(f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print("✅ Docker está funcionando corretamente!")
    print("=" * 50)

if __name__ == "__main__":
    main()

