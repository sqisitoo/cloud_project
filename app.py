from flask import Flask, render_template, request

app = Flask(__name__)


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    height_m = height_cm / 100
    return round(weight_kg / (height_m ** 2), 1)


def get_category(bmi: float) -> tuple[str, str]:
    if bmi < 18.5:
        return "Underweight", "category--underweight"
    elif bmi < 25.0:
        return "Normal weight", "category--normal"
    elif bmi < 30.0:
        return "Overweight", "category--overweight"
    else:
        return "Obese", "category--obese"


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height = float(request.form["height"])

            if weight <= 0 or height <= 0:
                raise ValueError("Values must be positive.")
            if weight > 500 or height > 300:
                raise ValueError("Values are out of realistic range.")

            bmi = calculate_bmi(weight, height)
            category, css_class = get_category(bmi)
            result = {"bmi": bmi, "category": category, "css_class": css_class}
        except (ValueError, KeyError) as e:
            error = str(e) if str(e) else "Invalid input. Please enter numeric values."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
