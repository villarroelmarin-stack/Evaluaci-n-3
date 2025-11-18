from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cambia-esta-clave"

@app.route("/")
def index():
    return render_template("index.html")

# -------- Ejercicio 1 --------
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "GET":
        return render_template("ejercicio1.html")

    try:
        n1 = float(request.form.get("nota1", ""))
        n2 = float(request.form.get("nota2", ""))
        n3 = float(request.form.get("nota3", ""))
        asistencia = float(request.form.get("asistencia", ""))
    except ValueError:
        flash("Ingresa solo números válidos.")
        return redirect(url_for("ejercicio1"))

    errores = []
    for i, n in enumerate([n1, n2, n3], start=1):
        if not (10 <= n <= 70):
            errores.append(f"La nota {i} debe estar entre 10 y 70.")
    if not (0 <= asistencia <= 100):
        errores.append("La asistencia debe estar entre 0 y 100.")
    if errores:
        for e in errores: flash(e)
        return redirect(url_for("ejercicio1"))

    promedio = round((n1 + n2 + n3) / 3, 1)
    estado = "APROBADO" if (promedio >= 40 and asistencia >= 75) else "REPROBADO"

    return render_template("resultado1.html",
                           promedio=promedio, asistencia=asistencia, estado=estado)

# -------- Ejercicio 2 --------
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "GET":
        return render_template("ejercicio2.html")

    n1 = (request.form.get("nombre1") or "").strip()
    n2 = (request.form.get("nombre2") or "").strip()
    n3 = (request.form.get("nombre3") or "").strip()
    if not n1 or not n2 or not n3:
        flash("Completa los tres nombres.")
        return redirect(url_for("ejercicio2"))

    ganador = max([n1, n2, n3], key=len)
    return render_template("resultado2.html", n1=n1, n2=n2, n3=n3,
                           ganador=ganador, largo=len(ganador))

if __name__ == "__main__":
    app.run(debug=True)
