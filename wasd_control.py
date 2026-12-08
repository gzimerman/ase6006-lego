"""Drive Boss man over Bluetooth from a keyboard-control window."""

import asyncio
import tkinter as tk
from pathlib import Path

from robot_connection import connect_robot

HUB_PROGRAM = Path(__file__).with_name("wasd_hub.py")
DRIVE_KEYS = ("w", "a", "s", "d")


class DriveWindow:
    def __init__(self):
        self.held_keys = []
        self.closed = False
        self.window = tk.Tk()
        self.window.title("Drive Boss man")
        self.window.resizable(False, False)
        tk.Label(
            self.window,
            text="W Forward     S Reverse     A Left     D Right\n"
                 "Space Brake     Q Quit",
            padx=24,
            pady=20,
        ).pack()

        self.window.bind("<KeyPress>", self.press)
        self.window.bind("<KeyRelease>", self.release)
        self.window.bind("<FocusOut>", self.clear_keys)
        self.window.protocol("WM_DELETE_WINDOW", self.close)

    def press(self, event):
        key = event.keysym.lower()
        if key in DRIVE_KEYS and key not in self.held_keys:
            self.held_keys.append(key)
        elif key == "space":
            self.clear_keys()
        elif key == "q":
            self.close()

    def release(self, event):
        key = event.keysym.lower()
        if key in self.held_keys:
            self.held_keys.remove(key)

    def clear_keys(self, _event=None):
        self.held_keys.clear()

    def close(self):
        self.clear_keys()
        self.closed = True

    @property
    def command(self):
        return self.held_keys[-1].encode("ascii") if self.held_keys else b" "


async def drive_from_window(hub, controller):
    loop = asyncio.get_running_loop()
    last_command = None
    next_refresh = 0
    while not controller.closed:
        controller.window.update()
        if controller.closed:
            break

        command = controller.command
        now = loop.time()
        if command != last_command or now >= next_refresh:
            await asyncio.wait_for(hub.write(command), timeout=1)
            last_command = command
            next_refresh = now + (0.5 if command == b" " else 0.1)
        await asyncio.sleep(0.02)


async def main():
    print("Connecting to Boss man...", flush=True)
    async with connect_robot() as hub:
        await hub.run(HUB_PROGRAM, wait=False, print_output=False)
        ready = await asyncio.wait_for(hub.read_line(), timeout=5)
        if ready != "WASD ready":
            raise RuntimeError(f"The hub could not start WASD control: {ready}")

        controller = DriveWindow()
        try:
            await drive_from_window(hub, controller)
        finally:
            controller.window.destroy()

        await asyncio.wait_for(hub.write(b"q"), timeout=1)
        await asyncio.wait_for(hub.read_line(), timeout=2)


if __name__ == "__main__":
    asyncio.run(main())
