from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return "¡Mi Cuestionario está vivo en todo el mundo!"

# NOTA: No incluyas app.run() aquí.
