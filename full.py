import speech_recognition as sr
import time
import google.generativeai as genai
import smtplib
from email.message import EmailMessage

# ---------------------- CONFIG ----------------------
API_KEY = "AIzaSyCMSSf0wDGW6zsCoK6yPnYXMZeX9lEZOXM"
MODEL = "gemini-2.5-pro"
DOCTOR_EMAIL = "sonaldhanjal416@gmail.com"  # doctor’s email
SENDER_EMAIL = "sonarsh304@gmail.com"  # your gmail (patient’s system email)
SENDER_PASS = "gycb bxti flbd hibx"     # app password, not normal password!

# ---------------------- GEMINI SETUP ----------------------
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(MODEL)

# ---------------------- EMAIL FUNCTION ----------------------
def send_meeting_mail(meeting_link):
    try:
        msg = EmailMessage()
        msg["Subject"] = "Zoom Meeting Invitation from Patient"
        msg["From"] = SENDER_EMAIL
        msg["To"] = DOCTOR_EMAIL
        msg.set_content(f"Dear Doctor,\n\nThe patient has scheduled a meeting.\nJoin via this link:\n{meeting_link}\n\nRegards,\nTeleConsultation System")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER_EMAIL, SENDER_PASS)
            smtp.send_message(msg)
        print("📧 Email sent successfully to doctor!\n")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

# ---------------------- CALLBACK FUNCTION ----------------------
def callback(recognizer, audio):
    try:
        text = recognizer.recognize_google(audio)
        print(f"📝 You said: {text}")

        # --- Personal Info ---
        feat = model.generate_content(
            f"Extract the personal info like name, age, weight, address of patient and other such details in this sentence: {text}"
        )
        print(f"👤 Personal info: {feat.text.strip()}")

        # --- Symptoms ---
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
        pass
    except sr.RequestError as e:
        print(f"⚠️ API error: {e}")
    except Exception as e:
        print(f"❌ Gemini error: {e}")

# ---------------------- MAIN FUNCTION ----------------------
def main():
    print("👩‍⚕️ Welcome to TeleConsultation System\n")
    print("➡️ Please schedule a meeting using this link:")
    print("   https://us05web.zoom.us/meeting/schedule\n")

    meeting_link = input("🔗 Paste your Zoom meeting link here: ").strip()

    # Step 1: Send email to doctor
    send_meeting_mail(meeting_link)

    # Step 2: Start voice recognition after email sent
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("\n🎤 Live transcription started (Ctrl+C to stop)...\n")

    stop_listening = recognizer.listen_in_background(mic, callback)

    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        stop_listening()
        print("\n🛑 Stopped listening.")
 # ✅ AFTER you stop, now generate output from captured text
        print("🧠 Generating AI-based summary, please wait...\n")

        if len(transcribed_text.strip()) == 0:
            print("⚠️ No speech was captured.")
        else:
        # Example: Using Gemini or your AI model to generate response
            response = model.generate_content(f"Summarize the patient's symptoms: {transcribed_text}")
            print("\n💬 Doctor Summary:\n", response.text)
# ---------------------- RUN ----------------------
if __name__ == "__main__":
    main()
