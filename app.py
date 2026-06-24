from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import openai

app = Flask(__name__)
CORS(app)


@app.route('/')
def home():
    return render_template('index.html') 

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data['message']
    print(f"User said: {user_message}")
    bot_reply = get_ai_response(user_message)
    return jsonify({'reply': bot_reply})

def get_ai_response(my_message_here):
    client = openai.OpenAI(api_key=open("API_KEY.txt", "r").read().strip())
    response = client.chat.completions.create(
        model="gpt-5.5",
        temperature=1,
        max_completion_tokens=1000,
        messages=[
            {"role": "assistant", "content": "You are a helpful assistant. Your name is Albert and you are 17 years old and your hobby is playing valorant."},
            {"role": "user", "content": my_message_here}
        ]
    )
    return response.choices[0].message.content

if __name__ == '__main__':
    app.run(debug=True, port=5000)
