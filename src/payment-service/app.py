import os
import uuid
import datetime
from flask import Flask, jsonify, request

app = Flask(__name__)

PAYMENTS_DB = []

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "UP",
        "service": "payment-service",
        "timestamp": datetime.datetime.utcnow().isoformat()
    }), 200

@app.route('/api/v1/payments/process', methods=['POST'])
def process_payment():
    data = request.get_json() or {}
    order_id = data.get('order_id', 'ORD-DEMO')
    amount = data.get('amount', 199.99)
    payment_method = data.get('payment_method', 'CREDIT_CARD')

    payment = {
        "payment_id": f"PAY-{uuid.uuid4().hex[:8].upper()}",
        "order_id": order_id,
        "amount": amount,
        "payment_method": payment_method,
        "status": "COMPLETED",
        "processed_at": datetime.datetime.utcnow().isoformat()
    }

    PAYMENTS_DB.append(payment)
    return jsonify({"message": "Payment processed successfully", "payment": payment}), 200

@app.route('/api/v1/payments/status/<payment_id>', methods=['GET'])
def get_payment_status(payment_id):
    for p in PAYMENTS_DB:
        if p['payment_id'] == payment_id:
            return jsonify(p), 200
    return jsonify({"error": "Payment record not found"}), 404

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5004))
    app.run(host='0.0.0.0', port=port)
