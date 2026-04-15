from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)  # Permet au site HTML de communiquer avec Python

# Simulation d'une réponse d'IA 
# (À remplacer par l'appel API OpenAI ou Gemini plus tard)
def get_ai_response(user_message):
    msg = user_message.lower()
    if "service" in msg:
        return "Nous proposons l'architecture web, le design UI/UX et le SEO."
    elif "contact" in msg:
        return "Vous pouvez nous contacter via le formulaire ou au +33 1 23 45 67 89."
    else:
        return f"Je suis l'assistant PRO-WEB. Vous avez dit : '{user_message}'. Comment puis-je vous aider davantage ?"

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_query = data.get("message")
    
    if not user_query:
        return jsonify({"error": "Message vide"}), 400
    
    response_text = get_ai_response(user_query)
    return jsonify({"response": response_text})

if __name__ == '__main__':
    app.run(port=6395, debug=True)