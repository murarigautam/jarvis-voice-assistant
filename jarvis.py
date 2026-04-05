import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import datetime
recognizer = sr.Recognizer()
r = sr.Recognizer()
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()


def processCommand(c):
    
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open Firefox" in c.lower():
         webbrowser.open("https://Firefox.com")
    elif "open youtube" in c.lower():
         webbrowser.open("https://youtube.com")
    elif "open whatsapp" in c.lower():
         webbrowser.open("https://whatsapp.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    elif "time" in c:
       time = datetime.datetime.now().strftime("%H:%M")
       speak(f"The time is {time}")






if __name__ =="__main__":
    speak("initializing jarvis.....")
    r = sr.Recognizer()
    while True:
    #  "listen for the wake word for jarvis"
       
        print("recognizing......")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                r.adjust_for_ambient_noise(source)
                audio = r.listen(source, timeout=5, phrase_time_limit=3)
            word = r.recognize_google(audio) 
            print("You said:", word)
            if "jarvis" in word.lower():
                speak("Ya")
                # listen for command
                with sr.Microphone() as source:
                 print("jarvis Active.....")
                 r.adjust_for_ambient_noise(source)
                 audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)
                 command = r.recognize_google(audio) 
                 print("command",command)

                 processCommand(command)
        except Exception as e:
            print("Error; {0}".format(e)) 

            







# import speech_recognition as sr
# import webbrowser
# import pyttsx3
# import musiclibrary

# # 🎤 recognizer
# r = sr.Recognizer()

# # 🔊 voice engine
# engine = pyttsx3.init('sapi5')
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[0].id)  # male voice
# engine.setProperty('rate', 170)

# def speak(text):
#     print("Speaking:", text)
#     engine.say(text)
#     engine.runAndWait()

# # 🌐 command handler
# def processCommand(c):
#     c = c.lower()

#     if "open google" in c:
#         webbrowser.open("https://google.com")

#     elif "open instagram" in c:
#         webbrowser.open("https://instagram.com")

#     elif "open linkedin" in c:
#         webbrowser.open("https://linkedin.com")

#     elif "open firefox" in c:
#         webbrowser.open("https://firefox.com")

#     elif "open youtube" in c:
#         webbrowser.open("https://youtube.com")

#     elif "open whatsapp" in c:
#         webbrowser.open("https://whatsapp.com")

#     elif c.startswith("play"):
#         try:
#             song = c.split(" ")[1]
#             link = musiclibrary.music[song]
#             webbrowser.open(link)
#         except:
#             speak("Song not found")

#     else:
#         speak("Command not recognized")

# # 🚀 main
# if __name__ == "__main__":
#     speak("Initializing Jarvis")

#     while True:
#         try:
#             # 👂 wake word listening
#             with sr.Microphone() as source:
#                 print("Listening...")
#                 r.adjust_for_ambient_noise(source)
#                 audio = r.listen(source, timeout=5, phrase_time_limit=3)

#             word = r.recognize_google(audio)
#             print("You said:", word)

#             # 🔥 wake word detection (smart)
#             if any(w in word.lower() for w in ["jarvis", "service", "travis"]):
#                 speak("Ya")

#                 # 🎤 command listening
#                 with sr.Microphone() as source:
#                     print("Jarvis Active...")
#                     r.adjust_for_ambient_noise(source)
#                     audio = r.listen(source, timeout=5, phrase_time_limit=4)

#                 command = r.recognize_google(audio)
#                 print("Command:", command)

#                 processCommand(command)

#         except sr.WaitTimeoutError:
#             print("⏳ Timeout: kuch bola nahi")

#         except sr.UnknownValueError:
#             print("❌ Samajh nahi aaya")

#         except Exception as e:
#             print("Error:", e)