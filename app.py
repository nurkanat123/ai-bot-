import os
from flask import Flask, render_template, request
from groq import Groq

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    response = ""

    if request.method == "POST":
        message = request.form.get("message")

        completion = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message}
            ]
        )

        response = completion.choices[0].message.content

    return render_template("index.html", message=message, response=response)

if __name__ == "__main__":
    app.run(debug=True)
