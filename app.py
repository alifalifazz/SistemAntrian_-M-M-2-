from flask import Flask, render_template, request

app = Flask(__name__)

# FILTER UNTUK TAMPILAN ANGKA
def pretty(x, max_dec=4):
    """
    Mengubah tampilan angka agar:
    4.0     -> 4
    3.0     -> 3
    0.2500  -> 0.25
    0.3333  -> 0.3333
    4.8000  -> 4.8
    """
    try:
        x = float(x)
    except (ValueError, TypeError):
        return str(x)

    if x.is_integer():
        return str(int(x))

    s = f"{x:.{max_dec}f}".rstrip("0").rstrip(".")
    return s

app.jinja_env.filters["pretty"] = pretty


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():
    try:
        # ambil input
        arrival_time = float(request.form.get("arrival_time", ""))
        service_time = float(request.form.get("service_time", ""))

        # validasi positif
        if arrival_time <= 0 or service_time <= 0:
            return "Error: Input harus bernilai positif (lebih dari 0)."

        # Parameter
        lambd = 1 / arrival_time
        mu = 1 / service_time

        # Utilisasi M/M/2
        rho = lambd / (2 * mu)
        if rho >= 1:
            return "Error: Sistem tidak stabil (ρ ≥ 1)."

        # Nilai antara
        lambd_over_2 = lambd / 2
        mu_minus_l_over_2 = mu - lambd_over_2

        # Hindari pembagian nol / negatif
        if mu_minus_l_over_2 <= 0:
            return "Error: Perhitungan tidak valid karena (μ − λ/2) ≤ 0."

        lambd_sq = lambd ** 2
        denom_wq = 2 * mu * mu_minus_l_over_2

        # Hasil akhir
        W = 1 / mu_minus_l_over_2
        Wq = lambd_sq / denom_wq

        return render_template(
            "result.html",
            arrival_time=arrival_time,
            service_time=service_time,
            lambd=lambd,
            mu=mu,
            rho=rho,
            W=W,
            Wq=Wq,
            lambd_over_2=lambd_over_2,
            mu_minus_l_over_2=mu_minus_l_over_2,
            lambd_sq=lambd_sq,
            denom_wq=denom_wq
        )

    except (ValueError, TypeError):
        return "Error: Input tidak valid. Pastikan input angka."


if __name__ == "__main__":
    app.run(debug=True)
