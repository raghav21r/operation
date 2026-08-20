# ⚡ SupplyChain.AI — Enterprise Platform

An autonomous, AI-driven supply chain orchestration platform featuring predictive inventory intelligence, real-time freight tracking, supplier performance analytics, and dynamic restock approval workflows.

---

## 🌟 Key Features & Interconnected Modules

- **🔐 Enterprise Authentication (`/` / `index.html`)**
  - High-security login with corporate SSO, hardware biometric key simulation, and real-time global telemetry visual.
- **📊 Executive Dashboard (`/dashboard` / `dashboard.html`)**
  - Real-time OTIF (On-Time In-Full) tracking, supply chain elasticity gauges, global node health, interactive live map hotspots, and autonomous disruption alerts.
- **📦 Inventory Intelligence (`/inventory` / `inventory.html`)**
  - Multi-warehouse SKU balances, turnover rates, storage cost analysis, stockout risk indicators, and 1-click "Restock SKU" PO drafting.
- **🚚 Orders & Freight Tracking (`/orders` / `orders.html`)**
  - Live GPS transit monitoring, customs milestone clearance timeline, freight exception expedite routing, and "Create New Order" modal.
- **🏭 Supplier Performance Management (`/suppliers` / `suppliers.html`)**
  - Vendor scorecards, historical defect rate analytics, SLA fulfillment, AI-vetted trust scores, and direct "Draft PO" actions.
- **🤖 AI Demand Forecasting & Insights (`/ai-insights` / `ai-insights.html`)**
  - Machine-learning driven demand prediction, autonomous safety-stock calculations, interactive "AI Copilot" multi-modal assistant, and 1-click PO acceptance into the Restock Authorization queue.
- **✍️ Restock Approval Workflows (`/restock-approval` / `restock-approval.html`)**
  - Multi-tier financial threshold authorization, automated vendor quote comparison, 1-click ERP sync, and dynamic dispatch into active tracking.

---

## 🛠️ Architecture & Tech Stack

- **Frontend:** Responsive Dark-Theme Enterprise Glassmorphism (Tailwind CSS, Geist & Inter Typography, Material Symbols, `supplychain.js` unified client engine).
- **Backend API:** FastAPI (Python 3.11+ / 3.13+) with SQLite & SQLAlchemy ORM.
- **AI Simulation Engine:** Google GenAI / Gemini 3.1 SDK with predictive reasoning fallback.
- **Interconnected State:** Shared state sync across UI modules and REST API endpoints.

---

## 🚀 Running Locally

### 1. Run the Full-Stack Application (Backend + Frontend)

From the project root directory, run:

```bash
# Start the full-stack server
python main.py
```

- 🌐 **Web Application Portal:** [http://localhost:8000](http://localhost:8000)
- 📚 **Interactive Swagger API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
- 📖 **ReDoc API Documentation:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

### 2. Available Routes

| Module | URL | Legacy Template Alias |
| :--- | :--- | :--- |
| **Login Portal** | `http://localhost:8000/` | `index.html`, `supplychain_2_login___supplychain_ai.html` |
| **Executive Dashboard** | `http://localhost:8000/dashboard` | `dashboard.html`, `supplychain_4_dashboard___supplychain_ai.html` |
| **Orders & Logistics** | `http://localhost:8000/orders` | `orders.html`, `supplychain_8_orders___supplychain_ai.html` |
| **Inventory Intelligence** | `http://localhost:8000/inventory` | `inventory.html`, `supplychain_3_inventory___supplychain_ai.html` |
| **Supplier Scorecards** | `http://localhost:8000/suppliers` | `suppliers.html`, `supplychain_14_suppliers___supplychain_ai.html` |
| **AI Demand Forecasting**| `http://localhost:8000/ai-insights` | `ai-insights.html`, `supplychain_13_ai_recommendation___supplychai.html` |
| **Restock Approvals** | `http://localhost:8000/restock-approval` | `restock-approval.html`, `supplychain_6_restock_approval___supplychain.html` |

---

## 📁 Project Structure

```
├── main.py                                            # Unified root launcher (Python / FastAPI / Uvicorn)
├── supplychain.js                                     # Central client engine (State, Modals, AI Copilot, Toast)
├── global_supply_map.jpg                              # High-resolution telemetry background & visual map
├── index.html                                         # Authentication Portal
├── dashboard.html                                     # Executive Dashboard
├── inventory.html                                     # Inventory Intelligence
├── orders.html                                         # Orders & Freight Logistics
├── suppliers.html                                     # Supplier Performance & Scorecards
├── ai-insights.html                                   # AI Demand Forecasting & Recommendations
├── restock-approval.html                              # Restock Purchase Approval Desk
├── backend/
│   ├── main.py                                        # FastAPI Application & Static Asset Server
│   ├── database.py                                    # SQLAlchemy SQLite Database Session & Engine
│   ├── models.py                                      # Database Models (Users, Orders, Inventory, Suppliers, POs)
│   ├── schemas.py                                     # Pydantic Request/Response Contract Schemas
│   ├── seed_data.py                                   # Database Seeder & Mock Data Initializer
│   ├── ai_service.py                                  # Gemini AI Copilot & Simulation Engine
│   └── routers/
│       ├── auth.py                                    # Authentication APIs
│       ├── orders.py                                  # Orders & Logistics APIs
│       ├── inventory.py                               # Inventory & Stock Level APIs
│       ├── suppliers.py                               # Supplier Scorecard APIs
│       ├── approvals.py                               # Restock Purchase Approval APIs
│       └── ai.py                                      # Copilot Simulation & Neural Forecast APIs
└── requirements.txt                                   # Python Dependencies
```

---

© 2026 SupplyChain.AI Enterprise. All rights reserved.
