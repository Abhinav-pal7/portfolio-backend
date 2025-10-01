from flask import Flask, request, jsonify
from flask_mail import Mail, Message

app = Flask(__name__)

# Configure email details
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'abhinav27052009@gmail.com'            # Your email
app.config['MAIL_PASSWORD'] = 'orvyajopxwddzvpp'              # Your app password

mail = Mail(app)

@app.route('/contact', methods=['POST'])
def contact():
    data = request.form
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')

    msg = Message(subject="New contact form message",
                  sender=app.config['MAIL_USERNAME'],
                  recipients=[app.config['MAIL_USERNAME']])
    msg.body = f"From: {name} <{email}>\n\n{message}"
    try:
        mail.send(msg)
        return jsonify({'status': 'success', 'message': 'Message sent successfully'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
