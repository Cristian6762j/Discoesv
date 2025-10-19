#!/usr/bin/env python3
import sys

def main():
    if len(sys.argv) > 1:
        print(f"Argumento recibido: {sys.argv[1]}")
    else:
        print("No se recibieron argumentos")

if __name__ == "__main__":
    main()
