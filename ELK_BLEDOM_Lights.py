import asyncio
import sys
from bleak import BleakScanner, BleakClient

# ==================== CONFIG ====================
DEVICE_NAME_PREFIX = "ELK-BLEDOM"      # Change only if your lights use a different prefix

# Common commands for most Elk Bledom lights
ON_CMD  = bytes.fromhex('7e 00 04 f0 00 01 ff 00 ef')
OFF_CMD = bytes.fromhex('7e 00 04 00 00 00 ff 00 ef')

def make_brightness_cmd(level: int) -> bytes:
    level = max(0, min(255, level))
    return bytes([0x7E, 0x00, 0x01, level, 0x00, 0x00, 0x00, 0x00, 0xEF])

def make_color_cmd(r: int, g: int, b: int) -> bytes:
    r, g, b = max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b))
    return bytes([0x7E, 0x00, 0x05, 0x03, r, g, b, 0x00, 0xEF])

WRITE_UUID = "0000fff3-0000-1000-8000-00805f9b34fb"

async def main():
    print("=== ELK-BLEDOM Lights Controller ===\n")
    
    print("Scanning for lights...")
    devices = await BleakScanner.discover(timeout=8.0)
    
    target = next((d for d in devices if d.name and d.name.startswith(DEVICE_NAME_PREFIX)), None)
    
    if not target:
        print("❌ Lights not found. Make sure they are powered on and Bluetooth is enabled.")
        return

    print(f"✅ Found {target.name} ({target.address})")

    try:
        async with BleakClient(target.address) as client:
            print("✅ Connected successfully!\n")

            while True:
                print("1. Turn ON")
                print("2. Turn OFF")
                print("3. Set Brightness (0-255)")
                print("4. Set Color (R G B)")
                print("0. Exit")
                
                try:
                    choice = int(input("\nEnter choice: "))
                except ValueError:
                    print("Invalid input. Try again.")
                    continue

                if choice == 0:
                    break
                elif choice == 1:
                    await client.write_gatt_char(WRITE_UUID, ON_CMD, response=False)
                    print("✅ Lights ON")
                elif choice == 2:
                    await client.write_gatt_char(WRITE_UUID, OFF_CMD, response=False)
                    print("✅ Lights OFF")
                elif choice == 3:
                    try:
                        b = int(input("Enter brightness (0-255): "))
                        cmd = make_brightness_cmd(b)
                        await client.write_gatt_char(WRITE_UUID, cmd, response=False)
                        print(f"✅ Brightness set to {b}")
                    except ValueError:
                        print("❌ Invalid number")
                elif choice == 4:
                    try:
                        r, g, b = map(int, input("Enter R G B (0-255): ").split())
                        cmd = make_color_cmd(r, g, b)
                        await client.write_gatt_char(WRITE_UUID, cmd, response=False)
                        print(f"✅ Color set to R:{r} G:{g} B:{b}")
                    except:
                        print("❌ Please enter three numbers like: 255 100 50")

    except Exception as e:
        print(f"❌ Connection error: {e}")

    print("\nGoodbye!")

if __name__ == "__main__":
    asyncio.run(main())