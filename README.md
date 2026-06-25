# Flask Desk Calculator

A web-based desk calculator with a Python Flask backend and a modern dark-mode
HTML/CSS/JavaScript frontend.

## Features

- Flask route for the calculator page at `/`
- JSON API endpoint at `/calculate`
- Safe arithmetic evaluation for `+`, `-`, `*`, `/`, decimals, unary signs, and
  parentheses
- Friendly error handling for invalid syntax and division by zero
- Responsive 4x5 calculator button grid

## Run locally

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the Flask server:

   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.

## API

Send a POST request to `/calculate` with a JSON body:

```json
{
  "expression": "12.5/(2+3)"
}
```

Successful responses return:

```json
{
  "result": 2.5
}
```

Invalid expressions return a `400` status with an `error` message.
