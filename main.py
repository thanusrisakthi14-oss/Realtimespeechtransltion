import speech_recognition as sr

import pyttsx3 
from google import genai
import os

client=genai.Client(api_key="AQ.Ab8RN6IGUeQddFzcAJdzHFT-ldpoLM5ZZ9_Wx7NcVzKNNJI--Q")

def speak(text, language="en"):

    engine= pyttsx3.init()
    engine.setProperty('rate',150)
    voices= engine.getProperty('voices')

    if language == "en":
        engine.setProperty('voices',voices[0].id)
    else:
        engine.setProperty('voices',voices[1].id)

    engine.say(text)

    engine.runAndWait()

def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now....")
        audio=recognizer.listen(source)

    try:
        print("Recognizing speech....")
        text=recognizer.recognize_google(audio,language="en-US")
        print(f" You said: {text}")
        return text
    except sr.UnknownValueError:
        print ("Could not understand you...")
    except sr.RequestError as e:
        print (f"API Error: {e}")



def translate_text(text, target_language="es"):
    prompt=f"""
        Translate the following English text into {target_language}.Translated Text: {text}
"""
    response=client.models.generate_content(model="gemini-3.5-flash",contents=prompt)
    translate_text=response.text.strip()
    print(f"Translated text: { translate_text}")
    return translate_text


def display_language_op():
    print("Avaliable Language:")
    print("1.Tamil (ta)\n 2.Hindi (hi)\n 3.Telugu (te)")
    choice= input("Select the language (1-3): ")
    language_dict= {
        "1": "ta",
        "2": "hi",
        "3": "te"
    }
    return language_dict.get(choice,"es")


def main():
    target_language=display_language_op()
    orginal_text=speech_to_text()

    if orginal_text:
        translated_text=translate_text(orginal_text,target_language=target_language)
        speak(translated_text, language="en")


if __name__=="__main__":
    main()





