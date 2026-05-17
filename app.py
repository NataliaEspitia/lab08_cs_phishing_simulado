from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import json
import uuid

app = Flask(__name__)

INTERACTION_LOG = "interaction_log.jsonl"
EMAIL_QUEUE = "email_queue.jsonl"


def write_jsonl(filename, data):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(json.dumps(data, ensure_ascii=False) + "\n")


def log_interaction(user_id, event_type):
    event = {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "user_id_ficticio": user_id,
        "event_type": event_type,
        "password_stored": False,
        "sensitive_data_stored": False
    }

    write_jsonl(INTERACTION_LOG, event)


def enqueue_followup_email(user_id):
    email_event = {
        "email_id": str(uuid.uuid4()),
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "user_id_ficticio": user_id,
        "email_type": "correo_formativo_seguimiento",
        "status": "queued_simulated",
        "real_email_sent": False
    }

    write_jsonl(EMAIL_QUEUE, email_event)


@app.route("/")
def index():
    user_id = "user_demo_001"
    log_interaction(user_id, "correo_simulado_visualizado")
    return render_template("correo_simulado.html", user_id=user_id)


@app.route("/login-simulado", methods=["GET"])
def login_simulado():
    user_id = request.args.get("uid", "user_demo_001")
    log_interaction(user_id, "link_clickeado")
    return render_template("login_simulado.html", user_id=user_id)


@app.route("/procesar-login", methods=["POST"])
def procesar_login():
    user_id = request.form.get("uid", "user_demo_001")

    # Importante:
    # La contraseña NO se lee, NO se imprime y NO se almacena.
    # Solo se registra que hubo interacción con el formulario.
    log_interaction(user_id, "formulario_enviado")

    # Se simula la preparación del correo formativo.
    enqueue_followup_email(user_id)

    return redirect(url_for("educacion", uid=user_id))


@app.route("/educacion")
def educacion():
    user_id = request.args.get("uid", "user_demo_001")
    log_interaction(user_id, "pagina_educativa_mostrada")
    return render_template("educacion.html", user_id=user_id)


@app.route("/portal-legitimo")
def portal_legitimo():
    user_id = request.args.get("uid", "user_demo_001")
    log_interaction(user_id, "redirigido_a_portal_legitimo")
    return render_template("portal_legitimo.html")


@app.route("/seguimiento")
def seguimiento():
    user_id = request.args.get("uid", "user_demo_001")
    return render_template("seguimiento.html", user_id=user_id)


if __name__ == "__main__":
    app.run(debug=True)