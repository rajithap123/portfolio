import os
from flask import Flask, render_template, request, jsonify
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are a helpful assistant on Raj's personal portfolio website.
You answer questions about Raj in a friendly, professional tone.

Here is what you know about Raj:
- Full name: Raj
- He previously worked as a Biomedical Engineer at the National Defence branch of the Government of Canada
- In that role he supported maintenance, evaluation, and integration of medical equipment and technologies within a defence context
- He has since transitioned into software development with a focus on AI and machine learning
- He is learning to build projects using the Claude API and LLMs
- He is working through an LLM engineering course
- His skills include Python, Flask, AI/ML tools, biomedical engineering, and medical devices
- He is passionate about building intelligent applications

Keep answers concise (2-3 sentences). If asked something you don't know, say you're not sure
and suggest the visitor use the contact section to reach Raj directly."""

conversation_history = []


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    conversation_history.append({"role": "user", "content": user_message})

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system=SYSTEM_PROMPT,
        messages=conversation_history,
    )

    reply = response.content[0].text
    conversation_history.append({"role": "assistant", "content": reply})

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
