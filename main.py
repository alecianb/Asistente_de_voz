import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()

engine.setProperty("rate", 125)

engine.say("Hola, soy la asistente de voz")
engine.runAndWait()

reconocedor = sr.Recognizer()


with sr.Microphone() as source:
    print("Hablame, te estoy escuchando...")
    audio = reconocedor.listen(source)


try:
    mensaje = reconocedor.recognize_google(audio, language="es-AR")
    print("Vos dijiste:", mensaje)

    engine.say(mensaje)
    engine.runAndWait()

except sr.UnknownValueError:
    print("No pude entender lo que dijiste. Intentalo de nuevo.")
    engine.say("No pude entenderte. Intentalo de nuevo.")
    engine.runAndWait()

print("Vos dijiste:", mensaje)

engine.say(mensaje)
engine.runAndWait()