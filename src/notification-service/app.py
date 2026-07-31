import os
import datetime
from flask import Flask, jsonify, request

app = Flask(__name__)

NOTIFICATIONS_LOG = []

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "UP",
        "service": "notification-service",
        "timestamp": datetime.datetime.utcnow().isoformat()
    }), 200

@app.route('/api/v1/notifications/send', methods=['POST'])
def send_notification():
    data = request.get_json() or {}
    recipient = data.get('recipient', 'customer@example.com')
    subject = data.get('subject', 'Order Confirmation')
    body = data.get('body', 'Thank you for your order!')

    notification = {
        "id": f"NOTIF-{len(NOTIFICATIONS_LOG) + 1}",
        "recipient": recipient,
        "subject": subject,
        "body": body,
        "status": "DELIVERED",
        "sent_at": datetime.datetime.utcnow().isoformat()
    }

    NOTIFICATIONS_LOG.append(notification)
    return jsonify({"message": "Notification dispatched", "notification": notification}), 200

@app.route('/api/v1/notifications/history', methods=['GET'])
def get_history():
    return jsonify({"history": NOTIFICATIONS_LOG, "count": len(NOTIFICATIONS_LOG)}), 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5005))
    app.run(host='0.0.0.0', port=port)
