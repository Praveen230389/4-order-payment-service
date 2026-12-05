# 4-order-payment-service

FastAPI checkout and order history microservice listening on port `8003`.

## Dynamic Frontend Integration
When `4-order-payment-service` is not deployed, `1-frontend-service` locks checkout and shows `"Service Not Deployed Yet"`.
Once deployed (`order-payment-svc:8003`), checkout and order history go live automatically.

## Endpoints
- `GET /health`, `GET /ready`
- `GET /api/orders`, `POST /api/orders`
