#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script simples para testar execução em Docker
"""
import sys
import platform
from datetime import datetime
import io
import time

# Configurar encoding UTF-8 para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def main():
    print("=" * 50)
    print("Hello from Docker!")
    print("=" * 50)
    print(f"Python version: {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    print(f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print("Docker esta funcionando corretamente!")
    print("=" * 50)
    time.sleep(300)
    print("300 segundos passados, finalizando o programa...")
    print("=" * 50)
if __name__ == "__main__":
    main()

