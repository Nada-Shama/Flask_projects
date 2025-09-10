from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/result', methods=['POST'])
def result():
    print("Got POST Info:", request.form)

    name = request.form['name']
    dojo_location = request.form['dojo_location']
    language = request.form['language']
    comment = request.form['comment']

    return render_template(
        "result.html",
        name=name,
        dojo_location=dojo_location,
        language=language,
        comment=comment
    )

if __name__ == "__main__":
    app.run(debug=True)
