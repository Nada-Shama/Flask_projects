from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def checkerboard():
    return render_template("index.html", rows=8, cols=8, color1='white', color2="brown")

@app.route('/<int:rows>')
def rows_route(rows):
    return render_template("index.html", rows=rows, cols=rows, color1='white', color2="brown")

@app.route('/<int:rows>/<int:cols>')
def rows_cols(rows, cols):
    return render_template("index.html", rows=rows, cols=cols, color1='white', color2="brown")

@app.route('/<int:rows>/<int:cols>/<color1>/<color2>')
def colors(rows, cols, color1, color2):
    return render_template("index.html", rows=rows, cols=cols, color1=color1, color2=color2)

if __name__ == '__main__':
    app.run(debug=True)
