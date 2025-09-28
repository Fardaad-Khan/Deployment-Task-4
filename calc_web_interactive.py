from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Calculator Web App</title>
  <style>
    body {
      background: #1e1e2f;
      color: #f0f0f0;
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
    }
    .calculator {
      background: #2e2e4d;
      padding: 30px 40px;
      border-radius: 15px;
      box-shadow: 0 0 20px rgba(0,0,0,0.5);
      width: 350px;
      text-align: center;
    }
    h2 {
      margin-bottom: 25px;
      color: #ffd700;
    }
    input, select {
      padding: 10px;
      margin: 10px 0;
      width: 80%;
      border-radius: 5px;
      border: none;
      outline: none;
      font-size: 16px;
    }
    input[type="submit"] {
      background-color: #ffd700;
      color: #1e1e2f;
      font-weight: bold;
      cursor: pointer;
      transition: 0.3s;
    }
    input[type="submit"]:hover {
      background-color: #ffbf00;
    }
    .result {
      margin-top: 20px;
      font-size: 20px;
      color: #00ff7f;
    }
  </style>
</head>
<body>
  <div class="calculator">
    <h2>Interactive Calculator</h2>
    <form method="POST">
      <input type="number" step="any" name="a" placeholder="Enter number 1" required><br>
      <input type="number" step="any" name="b" placeholder="Enter number 2" required><br>
      <select name="operation">
        <option value="add">Addition (+)</option>
        <option value="subtract">Subtraction (-)</option>
        <option value="multiply">Multiplication (×)</option>
        <option value="divide">Division (÷)</option>
      </select><br>
      <input type="submit" value="Calculate">
    </form>
    {% if result is not none %}
      <div class="result">Result: {{ result }}</div>
    {% endif %}
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            op = request.form["operation"]
            if op == "add":
                result = a + b
            elif op == "subtract":
                result = a - b
            elif op == "multiply":
                result = a * b
            elif op == "divide":
                result = a / b if b != 0 else "Error: Division by zero"
        except ValueError:
            result = "Invalid input"
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
