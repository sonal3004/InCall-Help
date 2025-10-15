import speech_recognition as sr
import time
import google.generativeai as genai

# Replace with your API key
API_KEY = "AIzaSyCMSSf0wDGW6zsCoK6yPnYXMZeX9lEZOXM"
MODEL = "gemini-2.5-pro"

# Configure Gemini
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(MODEL)

def callback(recognizer, audio):
    try:
        text = recognizer.recognize_google(audio)
        print(f"📝 You said: {text}")
        # Extract features 
        feat = model.generate_content(
            f"Extract the personal info like name, age, weight, address of patient and other such details in this sentence: {text}"
        )
        features = feat.text.strip()
        print(f"personal info: {features}")

        # --- Extract symptoms ---
        symp = model.generate_content(
            f"Extract only the symptoms of skin problems in this sentence: {text}"
        )
        symptoms = symp.text.strip()
        print(f"💡 Symptoms: {symptoms}")

        # --- Suggestions ---
        sug = model.generate_content(
            f"Give 5 points for each -> preventions, home remedies, suggestions for {symptoms}"
        )
        print(f"📋 Suggestions:\n{sug.text.strip()}")

    except sr.UnknownValueError:
        pass  # ignore unintelligible speech
    except sr.RequestError as e:
        print(f"⚠️ API error: {e}")
    except Exception as e:
        print(f"❌ Gemini error: {e}")

def main():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("🎤 Live transcription started (Ctrl+C to stop)...\n")

    stop_listening = recognizer.listen_in_background(mic, callback)

    try:
        while True:
            time.sleep(0.1)  # keep program alive
    except KeyboardInterrupt:
        stop_listening()
        print("\n🛑 Stopped listening.")

if __name__ == "__main__":
    main()
# gycb bxti flbd hibx