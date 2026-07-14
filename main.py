from core.speech import speak
from core.listen import listen
from core.commands import execute

def main():
    speak("Jarvis is  online.")

    while True:
            print("Waiting for wake word...")

            wake = listen()

            if "hey jarvis" in wake:
                    speak("Yes Sir. I'm listening.")

                    while True:
                            command = listen()

                            if not command:
                                    continue
                            
                            if "go to sleep" in command:
                                    speak("Going to sleep.")

                                    break
                            
                            if not execute(command):
                                    return

if __name__ == "__main__":
                main()