from flask import Flask, jsonify

app = Flask(__name__)

def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n debe ser >= 0")
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

def etiqueta_paridad(n: int) -> str:
    return "par" if n % 2 == 0 else "impar"

# Ruta para un mensaje de ayuda 
@app.get("/")
def root():
    return jsonify(msg="Usa /api/factorial/<n>. Ejemplo: /api/factorial/5"), 200

# Ruta principal donde solo  se cambia el número
@app.get("/api/factorial/<int:n>")
def get_factorial(n: int):
    try:
        f = factorial(n)
    except ValueError as e:
        return jsonify(error=str(e)), 400

    return jsonify(
        numero=n,
        factorial=str(f),
        etiqueta=etiqueta_paridad(n)
    ), 200

# ruta corta por si se quiere 
@app.get("/<int:n>")
def redirect_factorial(n: int):
    return get_factorial(n)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
