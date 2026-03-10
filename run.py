import os
import webbrowser
import threading
import uvicorn

def open_browser():
    # Get the absolute path to the index.html file
    file_path = os.path.abspath("index.html")
    
    # Format it as a proper browser URL and open it
    # We replace backslashes with forward slashes for the browser
    browser_url = f"file:///{file_path.replace(chr(92), '/')}"
    print(f"\n[+] Opening Application in your Web Browser: {browser_url}\n")
    webbrowser.open(browser_url)

if __name__ == "__main__":
    print("Starting AI Adaptive Testing Engine...")
    
    # Set a timer to open the browser automatically in 1.5 seconds
    # (Giving the server a moment to start up first)
    threading.Timer(1.5, open_browser).start()
    
    # Start the FastAPI backend server
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
