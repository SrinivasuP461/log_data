import os
import csv
import time
import json
import webview


class Api:
    def __init__(self):
        self.logging = False
        self.file = None
        self.writer = None
        self.filename = ""

    def start_logging(self):
        if self.logging:
            return {"success": False, "error": "Already logging"}

        timestamp = time.strftime("%Y%m%d_%H%M%S")
        self.filename = os.path.join(os.path.abspath("."), f"log_{timestamp}.csv")

        self.file = open(self.filename, "w", newline="")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["timestamp", "data"])

        self.logging = True
        return {"success": True, "filename": self.filename}

    def saveData(self, data):
        if not self.logging:
            return {"success": False, "error": "Not logging"}

        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        self.writer.writerow([timestamp, json.dumps(data)])
        self.file.flush()

        return {"success": True}

    def stop_logging(self):
        if not self.logging:
            return {"success": False, "error": "Not logging"}

        self.logging = False
        self.file.close()
        return {"success": True, "filename": self.filename}


if __name__ == "__main__":
    api = Api()

    index_html = os.path.join(os.path.abspath("."), "index2.html")

    window = webview.create_window(
        title="Data Logger",
        url=index_html,
        js_api=api,
        width=400,
        height=400,
        # fullscreen=True,
        frameless=False
    )

    api.window = window
    webview.start(debug=False)
