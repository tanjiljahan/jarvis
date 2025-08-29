from jarvis import speak, takeCommand
from speech_interface import *

import webbrowser
import pywhatkit
import wikipedia
import pyautogui
import pyjokes
from PyDictionary import Dictionary 
import os

def taskExec():
    while True:
        # query = takeCommand()
        query = input("Enter something\n")

        if 'youtube search' in query:
            query = query.replace("jarvis","")
            query = query.replace("youtube search","")
            web = 'https://www.youtube.com/results?search_query=' + query
            webbrowser.open(web)
            speak("Done Sir")
        elif 'google search' in query:
            query = query.replace("jarvis","")
            query = query.replace("google search","")
            pywhatkit.search(query)
            speak("Done sir")
        elif 'play' in query or 'song' in query or "music" in query:
            query = query.replace("play","")
            query = query.replace("song","")
            query = query.replace("music","")
            pywhatkit.playonyt(query)
            speak(f"Ok sir, playing{query} on youtube")
        elif 'wikipedia' in query:
            query = query.replace("wikipedia","")
            wiki = wikipedia.summary(query,2)
            speak("According to wikipedia," + wiki)

        elif 'whatsapp' in query:
            if "to" in query:
                number = input("Enter the number yoou want to message\n")
                speak("Please tell me what message should I send")
                message = takeCommand()
                pywhatkit.sendwhatmessage_instantly(f"+880{number}", message, tab_close=True)
            else:
                default_number = 1628131236
                pywhatkit.sendwhatmessage_instantly(f"+880{default_number}", "This is a jarvis generated message", tab_close=True)
            speak("Done Sir")
        
        elif 'screenshot' in query:
            speak("Ok Sir")
            pywhatkit.take_screenshot("screenshot")
            speak("Here, take a look")
        
        elif 'close this tab' in query:
            pyautogui.keyDown('ctrl')
            pyautogui.press('w')
            pyautogui.keyUp('ctrl')
        
        elif 'open new tab' in query:
            pyautogui.keyDown('ctrl')
            pyautogui.press('t')
            pyautogui.keyUp('ctrl')
        
        elif 'open new window' in query:
            pyautogui.keyDown('ctrl')
            pyautogui.press('n')
            pyautogui.keyUp('ctrl')
        
        elif 'show history' in query:
            pyautogui.keyDown('ctrl')
            pyautogui.press('h')
            pyautogui.keyUp('ctrl')

        elif 'joke' in query:
            speak("Of course, here we go!")
            speak(pyjokes.get_joke())
        
        elif 'meaning' in query and "of" in query:
            prob = query.replace("what is the","")
            prob = query.replace("meaning of","")
            prob = query.replace("jarvis","")
            dict = Dictionary(prob.strip())
            meanings_list = dict.meanings()
            print(meanings_list)
         
        elif 'synonym' in query and "of" in query:
            prob = query.replace("what is the","")
            prob = query.replace("synonym of","")
            prob = query.replace("jarvis","")
            dict = Dictionary(prob.strip())
            synonym_list = dict.synonyms()
            print(synonym_list)
        
taskExec()