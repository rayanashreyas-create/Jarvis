import datetime
import webbrowser
import random
import pywhatkit
from core.ai import ask_ai
from core.speech import speak
from core.skills.skills.apps import open_app
from PIL import ImageGrab
from core.memory import remember,recall

def execute(command):
    print("EXECUTE RECEIVED:",command)

    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    elif "open youtube" in command:

        webbrowser.open("https://www.google.com")
        speak("Opening Google")
    elif "play" in command:
        song = command.replace("play","").strip()
        speak(f"Playing {song} on Youtube")
        pywhatkit.playonyt(song)
    elif "search youtube for" in command:
        query = command.replace("search youtube for", "").strip()
        url = f"https://www.youtube.com/results?search_query={query.replace('','+')}"
        speak(f"Searching Youtube for {query}")
        webbrowser.open(url)
    elif "search google for" in command:
        query = command.replace("search google for","").strip()
        url = f"https://www.google.com/search?q={query.replace('', '+')}"
        speak(f"Searching Google for {query}")
        webbrowser.open(url)
    elif "take screenshot" in command:
        screenshot = ImageGrab.grab()

        filename = datetime.datetime.now().strftime("Screenshot_%Y%m%d_%H%M%S.png")

        screenshot.save(filename)

        speak("Screenshot captured successfully.")

    elif "exit" in command or "goodbye" in command:
        speak("Goodbye! Have a nice day.")
        return False
    
    elif "open" in command:
        print("OPEN BLOCK WORKING")
        app = command.replace("open","").strip()
        app = app.lower()

        if open_app(app):
            responses = [f"Certainly sir, Opening{app}.",
                         f"Right away sir.",
                         f"Opening {app} now.",
                         f"As you wish sir."
                         ]
            import random
            speak(random.choice(responses))
        else:
            speak("I couldn't find that application.")
    elif "remember" in command:
        data = command.replace("remember","").strip()

        if " is " in data:
            key, value = data.split(" is ", 1)
            remember(key.strip(),value.strip())
            speak("I will remember that, sir.")
        else:
            speak("Please say it like: Remember my favourite color is blue.")
elif "what is my" in command:
key = command.replace("what is my", "").strip()

value = recall(key)

if value:
        speak(f"your {key} is {value}.")
    else:
        speak("I don't know that yet.")

else:
    reply = ask_ai(command)
    speak(reply)

return True

    
    

    


