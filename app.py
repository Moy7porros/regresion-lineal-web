from flask import Flask, render_template, request

app = Flask(__name__)

# Modelo lineal simple:
# ventas = 10 + 1.45 * publicidad

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/predecir", methods=["POST"])
def predecir():

    publicidad = float(request.form["publicidad"])

    resultado = round(10 + 1.45 * publicidad, 2)

    return render_template(
        "index.html",
        resultado=resultado
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)