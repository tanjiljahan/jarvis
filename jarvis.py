import pyttsx3
import speech_recognition as sr

assistant = pyttsx3.init("sapi5")

voices = assistant.getProperty('voices')
for voice in voices:
    print(voice.id)
    assistant.setProperty('voices',voices[0].id)

def speak(audio):
    print(" ")
    assistant.say(audio)
    print(" ")
    assistant.runAndWait()

def takeCommand():
    command = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening ...", end="", flush=True)

        command.pause_threshold = 1
        # command.phrase_threshold = 0.3
        # command.sample_rate = 48000
        # print(sr.Microphone.list_microphone_names())
        # command.dynamic_energy_threshold = True
        # command.operation_timeout = 5
        # command.non_speaking_duration = 0.5
        # command.dynamic_energy_adjustment = 2
        # command.dynamic_energy_threshold = True
        # command.energy_threshold = 4000
        # command.phrase_time_limit = 10
        # command.timeout = 5

        audio = command.listen(source)

        try:
            print('\r', end="",flush=True)
            print("Recognizing....",end="",flush=True)
            query = command.recognize_google(audio, language="en-in")
            print("\r",end="",flush=True)
            print(f"You said : {query}")
        
        except Exception as e:
            return "Not understand"
        
        return query.lower()
    
speak("Hi sir, how are you")
query = takeCommand()