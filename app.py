import os
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

load_dotenv()

app = Flask(__name__)

CONTACT_EMAIL = os.getenv('CONTACT_EMAIL', 'adetola.coke@gmail.com')
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
SMTP_USERNAME = os.getenv('SMTP_USERNAME')
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD')
SENDER_EMAIL = os.getenv('SENDER_EMAIL', SMTP_USERNAME or CONTACT_EMAIL)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/contact', methods=['POST'])
def contact():
    payload = request.get_json(silent=True) or request.form or {}
    name = (payload.get('name') or '').strip()
    email = (payload.get('email') or '').strip()
    message = (payload.get('message') or '').strip()

    if not name or not email or not message:
        return jsonify({'success': False, 'message': 'Please complete all fields.'}), 400

    if not SMTP_USERNAME or not SMTP_PASSWORD:
        return jsonify({
            'success': False,
            'message': 'Email delivery is not configured. Set SMTP_USERNAME and SMTP_PASSWORD in the environment or .env file.'
        }), 503

    msg = EmailMessage()
    msg['Subject'] = f'New portfolio message from {name}'
    msg['From'] = SENDER_EMAIL
    msg['To'] = CONTACT_EMAIL
    msg.set_content(
        f'Name: {name}\n'
        f'Email: {email}\n\n'
        f'Message:\n{message}'
    )

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)
    except Exception as exc:
        return jsonify({'success': False, 'message': f'Unable to send message: {exc}'}), 500

    return jsonify({'success': True, 'message': 'Your message was sent successfully.'})


if __name__ == '__main__':
    app.run(debug=True)
