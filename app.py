from flask import Flask, render_template, request

from model import translate


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    translation = ""

    if request.method == "POST":

        # Get English sentence from form
        sentence = request.form["sentence"]

        # Translate using our model
        translation = translate(sentence)

    return render_template(
        "index.html",
        translation=translation
    )



if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5001,
        debug=True
    )
