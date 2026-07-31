const express = require('express');
const path = require('path');
const axios = require('axios');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

// Service URLs from Environment Variables (K8s ClusterIP services)
const AUTH_SERVICE_URL = process.env.AUTH_SERVICE_URL || 'http://auth-service:5001';
const PRODUCT_SERVICE_URL = process.env.PRODUCT_SERVICE_URL || 'http://product-service:5002';
const ORDER_SERVICE_URL = process.env.ORDER_SERVICE_URL || 'http://order-service:5003';
const PAYMENT_SERVICE_URL = process.env.PAYMENT_SERVICE_URL || 'http://payment-service:5004';
const NOTIFICATION_SERVICE_URL = process.env.NOTIFICATION_SERVICE_URL || 'http://notification-service:5005';

// Health Check Endpoint
app.get('/health', (req, res) => {
  res.status(200).json({ status: 'UP', service: 'frontend', timestamp: new Date().toISOString() });
});

// Gateway API Proxy endpoints
app.get('/api/services/status', async (req, res) => {
  const services = [
    { name: 'auth-service', url: `${AUTH_SERVICE_URL}/health` },
    { name: 'product-service', url: `${PRODUCT_SERVICE_URL}/health` },
    { name: 'order-service', url: `${ORDER_SERVICE_URL}/health` },
    { name: 'payment-service', url: `${PAYMENT_SERVICE_URL}/health` },
    { name: 'notification-service', url: `${NOTIFICATION_SERVICE_URL}/health` }
  ];

  const results = await Promise.all(
    services.map(async (svc) => {
      try {
        const response = await axios.get(svc.url, { timeout: 2000 });
        return { name: svc.name, status: response.data.status || 'UP', details: response.data };
      } catch (err) {
        return { name: svc.name, status: 'DOWN', error: err.message };
      }
    })
  );

  res.json({ frontend: 'UP', services: results });
});

app.listen(PORT, () => {
  console.log(`Frontend service running on port ${PORT}`);
});
