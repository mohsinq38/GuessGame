from flask import Flask, request
import random

app = Flask(__name__)

# Game state
secret = random.randint(1, 100)
attempts = 0

@app.route('/')
def home():
    return '''
    <style>
    body {
    background: #0f0f0f;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    font-family: Arial;
}

.container {
    background: #1e1e1e;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 0 20px #00ffcc;
    text-align: center;
}

h2 {
    color: #00ffcc;
}

input {
    width: 200px;
    padding: 10px;
    font-size: 16px;
    text-align: center;
    background: black;
    color: #00ffcc;
    border: none;
    margin-bottom: 10px;
}

button {
    padding: 10px 15px;
    margin: 5px;
    border: none;
    border-radius: 8px;
    cursor: pointer;
}

.guess {
    background: #333;
    color: white;
}

.restart {
    background: red;
    color: white;
}

#result {
    color: white;
    margin-top: 15px;
}
</style>

<div class="container">
    <h2>🎯 Guess Number (1-100)</h2>

    <input id="input" placeholder="Enter number">

    <br>

    <button class="guess" onclick="guess()">Guess</button>
    <button class="restart" onclick="restart()">Restart</button>

    <p id="result"></p>
</div>

<script>
function guess() {
    let val = document.getElementById("input").value;

    fetch('/guess', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({num: val})
    })
    .then(res => res.text())
    .then(data => {
        document.getElementById("result").innerText = data;
        document.getElementById("input").value = "";
    });
}

function restart() {
    fetch('/restart', {method: 'POST'})
    .then(() => {
        document.getElementById("result").innerText = "Game restarted!";
        document.getElementById("input").value = "";
    });
}
</script>
'''

@app.route('/guess', methods=['POST'])
def guess():
    global attempts, secret

    data = request.get_json()
    num = int(data['num'])
    attempts += 1

    if num < secret:
        return f"Too low ⬇️ (Attempt {attempts})"
    elif num > secret:
        return f"Too high ⬆️ (Attempt {attempts})"
    else:
        return f"🎉 You won in {attempts} tries!"

@app.route('/restart', methods=['POST'])
def restart():
    global secret, attempts
    secret = random.randint(1, 100)
    attempts = 0
    return "ok"

if __name__ == '__main__':
    app.run(debug=True)