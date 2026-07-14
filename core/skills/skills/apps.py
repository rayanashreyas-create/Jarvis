import subprocess

def open_app(app_name):

    apps ={
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",\
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "paint": "mspaint.exe",
        "cmd": "cmd.exe",
        "explorer": "explorer.exe",

        "vscode": r"C:\Users\rayan\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd",
        "vs code": r"C:\Users\rayan\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd",
        "visual studio code": r"C:\Users\rayan\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd",
        "code": r"C:\Users\rayan\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd"
    }

    def open_app(app_name):
        app_name = app_name.lower()

    if app_name in apps:
        subprocess.Popen(apps[app_name])
        return True
    
    return False