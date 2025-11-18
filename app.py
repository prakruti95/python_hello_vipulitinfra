from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Prakruti-Tops!"

if __name__ == '__main__':
    print("Hello from Prakruti-Tops! App is starting...", flush=True)  # << add this line
    app.run(host='0.0.0.0', port=5000)
