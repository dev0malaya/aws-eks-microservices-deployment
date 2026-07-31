import os
import uuid
import datetime
from flask import Flask, jsonify, request

app = Flask(__name__)

ORDERS_DB = []

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "UP",
        "service": "order-service",
        "timestamp": datetime.datetime.utcnow().isoformat()
    }), 200

@app.route('/api/v1/orders', methods=['GET'])
def get_orders():
    return jsonify({"orders": ORDERS_DB, "count": len(ORDERS_DB)}), 200

@app.route('/api/v1/orders/create', methods=['POST'])
def create_order():
    data = request.get_json() or {}
    product_id = data.get('product_id', 'prod-101')
    quantity = data.get('quantity', 1)
    user_id = data.get('user_id', 'usr_102030')

    order = {
        "order_id": f"ORD-{uuid.uuid4().hex[:8].upper()}",
        "user_id": user_id,
        "product_id": product_id,
        "quantity": quantity,
        "status": "CREATED",
        "created_at": datetime.datetime.utcnow().isoformat()
    }

    ORDERS_DB.append(order)
    return jsonify({"message": "Order placed successfully", "order": order}), 201

@app.route('/api/v1/orders/<order_id>', methods=['GET'])
def get_order(order_id):
    for order in ORDERS_DB:
        if order['order_id'] == order_id:
            return jsonify(order), 200
    return jsonify({"error": "Order not found"}), 404

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5003))
    app.run(host='0.0.0.0', port=port)
