import requests
import tkinter as tk
from tkinter import ttk
from datetime import datetime, timezone
import threading
import time

API_URL = "https://ro.wikipedia.org/w/api.php"
POLL_INTERVAL = 5  # seconds

class WikiWatcherApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Wikipedia Recent Changes Monitor")
        self.geometry("800x600")

        self.text = tk.Text(self, wrap="word", font=("Segoe UI", 10))
        self.scroll = ttk.Scrollbar(self, command=self.text.yview)
        self.text.configure(yscrollcommand=self.scroll.set)
        self.text.pack(side="left", fill="both", expand=True)
        self.scroll.pack(side="right", fill="y")

        self.last_timestamp = datetime.utcnow().replace(tzinfo=timezone.utc)

        self.running = True
        threading.Thread(target=self.poll_changes, daemon=True).start()

    def poll_changes(self):
        while self.running:
            try:
                iso_timestamp = self.last_timestamp.strftime("%Y-%m-%dT%H:%M:%SZ")
                params = {
                    "action": "query",
                    "format": "json",
                    "list": "recentchanges",
                    "rcprop": "title|ids|sizes|flags|user|timestamp|comment",
                    "rclimit": "50",
                    "rcstart": iso_timestamp,
                    "rcdir": "newer",
                    "rcshow": "!bot|!anon|!categorization|!wikidata"
                }

                print(f"Fetching changes since: {iso_timestamp}")
                response = requests.get(API_URL, params=params)
                data = response.json()

                changes = data.get("query", {}).get("recentchanges", [])
                if changes:
                    self.last_timestamp = datetime.strptime(
                        changes[-1]["timestamp"], "%Y-%m-%dT%H:%M:%SZ"
                    ).replace(tzinfo=timezone.utc)

                    self.text.insert("end", f"\n=== {datetime.utcnow()} ===\n", "timestamp")
                    for change in changes:
                        line = (
                            f"Page: {change['title']}\n"
                            f"User: {change['user']}\n"
                            f"Time: {change['timestamp']}\n"
                            f"Comment: {change.get('comment', '')}\n"
                            f"Diff: https://ro.wikipedia.org/w/index.php?diff={change.get('revid', '')}&oldid={change.get('old_revid', '')}\n"
                            f"{'-'*60}\n"
                        )
                        self.text.insert("end", line)
                    self.text.see("end")

            except Exception as e:
                print(f"Error during poll: {e}")

            time.sleep(POLL_INTERVAL)

    def on_close(self):
        self.running = False
        self.destroy()

if __name__ == "__main__":
    app = WikiWatcherApp()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()
