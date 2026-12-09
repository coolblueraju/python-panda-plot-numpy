import pyttsx3
engine = pyttsx3.init()

engine.setProperty('rate', 150)    # Speed (default is ~200)
engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id) # Change voice (0=male, 1=female, varies by OS)


engine.say("Hey Raju I am good")
engine.runAndWait()

"""

import pyttsx3
engine = pyttsx3.init()
print(dir(engine))
This will show all available methods and attributes of the engine object.

"""
