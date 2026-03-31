from flask import Flask, Response
from twilio.twiml.voice_response import VoiceResponse, Start, Stream, Dial

app = Flask(__name__)

@app.route("/incoming-call", methods=['GET', 'POST'])
def handle_call():
    response = VoiceResponse()
    
    # 1. Die Warn-Ansage
    response.say("Dieser Anschluss ist geschützt. Zur Sicherheit wird dieses Gespräch von einer KI auf Betrugsmuster analysiert. Bitte warten Sie, Sie werden verbunden.", language="de-DE")
    
    # 2. Den Audio-Stream starten (für später, aktuell läuft das ins Leere, stört aber nicht)
    start = Start()
    start.stream(url="wss://deine-ngrok-adresse.ngrok-free.app/audio", track="both_tracks")
    response.append(start)
    
    # 3. Anruf über SIP an deine FRITZ!Box weiterleiten
    dial = Dial()
    # Hier rufen wir exakt den User 47110815 an deiner Domain an!
    dial.sip("sip:47110815@omaschutz-test.sip.us1.twilio.com")
    response.append(dial)
    
    return Response(str(response), mimetype='text/xml')

if __name__ == "__main__":
    app.run(port=3000, debug=True)