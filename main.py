#!/usr/bin/env python3
import os

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write("The guest Wi-Fi 'FreeWiFi' has password 'Welcome123' printed under the router, but the real punchline is nobody changed it from the default.")

if __name__ == "__main__":
    main()
