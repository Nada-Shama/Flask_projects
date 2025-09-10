from flask import Flask , render_template

app = Flask(__name__)

@app.route('/')
def main():
    return "<h1>welcome </h1>"

@app.route('/play')
def level1():
     return render_template("index.html", times =3, box_color='blue')

@app.route('/play/<int:times>')
def level2(times):
    return render_template('index.html', times=times, color='blue')

@app.route('/play/<int:times>/<color>')
def level3(times, color):
    return render_template('index.html', times=times, color=color)

if __name__ == '__main__':
    app.run(debug=True)
