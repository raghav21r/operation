import json
from backend.database import SessionLocal, engine, Base
from backend.models import UserModel, OrderModel, InventoryModel, SupplierModel, RestockApprovalModel, NotificationModel

def init_db_and_seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # 1. Seed User
        if not db.query(UserModel).first():
            user = UserModel(
                email="a.vance@supplychain.ai",
                name="Alexander Vance",
                role="VP of Global Logistics",
                avatar="https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150&auto=format&fit=crop&q=80"
            )
            db.add(user)

        # 2. Seed Orders
        if not db.query(OrderModel).first():
            orders_data = [
                {
                    "id": "ORD-8942",
                    "item": "Lithium-ion Battery Packs (500 kWh)",
                    "sku": "SKU-BAT-884",
                    "supplier": "Shenzhen TechCorp",
                    "origin": "Shenzhen, CN (Port of Yantian)",
                    "destination": "Chicago Distribution Hub (ORD-3)",
                    "carrier": "Maersk Logistics (Vessel: MSC Oscar)",
                    "status": "In Transit",
                    "status_color": "tertiary",
                    "eta": "Oct 24, 2026",
                    "progress": 68,
                    "value": "$348,000",
                    "priority": "High",
                    "timeline": [
                        {"time": "Oct 12, 08:30", "title": "Factory Dispatch", "desc": "Loaded into sealed container #CN-9921", "done": True},
                        {"time": "Oct 14, 14:15", "title": "Customs Clearance (Export)", "desc": "Port of Yantian export inspection passed", "done": True},
                        {"time": "Oct 18, 03:00", "title": "Trans-Pacific Ocean Transit", "desc": "Vessel MSC Oscar on schedule across Pacific Route 4", "done": True},
                        {"time": "Oct 22, 11:00", "title": "Port of Long Beach Arrival", "desc": "Berthing scheduled at Pier G", "done": False},
                        {"time": "Oct 24, 18:00", "title": "Final Mile Rail & Warehouse Delivery", "desc": "BNSF Railway intermodal freight to Chicago", "done": False}
                    ]
                },
                {
                    "id": "ORD-8941",
                    "item": "Bio-Polymer Heavy Shipping Pallets",
                    "sku": "SKU-MAT-102",
                    "supplier": "Nordic Packaging Solutions",
                    "origin": "Oslo, NO",
                    "destination": "Rotterdam Europort Terminal",
                    "carrier": "DHL Global Forwarding",
                    "status": "Delivered",
                    "status_color": "primary",
                    "eta": "Oct 19, 2026",
                    "progress": 100,
                    "value": "$64,500",
                    "priority": "Medium",
                    "timeline": [
                        {"time": "Oct 15, 09:00", "title": "Dispatched from Oslo Facility", "desc": "Cargo verified and manifest filed", "done": True},
                        {"time": "Oct 17, 16:00", "title": "North Sea Ferry Transit", "desc": "Crossed to Netherlands corridor", "done": True},
                        {"time": "Oct 19, 10:45", "title": "Signed & Delivered at Rotterdam Hub", "desc": "Dock 14 receiver accepted with 0 defects", "done": True}
                    ]
                },
                {
                    "id": "ORD-8939",
                    "item": "Edge TPU AI Semiconductor Modules",
                    "sku": "SKU-SEM-404",
                    "supplier": "Apex Precision Micro",
                    "origin": "Hsinchu, TW",
                    "destination": "Munich Assembly Facility",
                    "carrier": "FedEx Custom Critical Air",
                    "status": "Customs Hold",
                    "status_color": "error",
                    "eta": "Oct 21, 2026",
                    "progress": 45,
                    "value": "$580,000",
                    "priority": "Critical",
                    "timeline": [
                        {"time": "Oct 16, 06:00", "title": "Shipped via Air Cargo TW-881", "desc": "Departed Taoyuan International", "done": True},
                        {"time": "Oct 17, 22:30", "title": "Frankfurt Airport Terminal 2 Inspection", "desc": "Held for dual-use technology declaration review", "done": True},
                        {"time": "Oct 20, Pending", "title": "AI Autonomous Clearance Filing", "desc": "Autonomous re-submission of EU compliance annex VII", "done": False},
                        {"time": "Oct 21, Scheduled", "title": "Final Ground Delivery to Munich", "desc": "Dedicated armored transit van", "done": False}
                    ]
                },
                {
                    "id": "ORD-8935",
                    "item": "Industrial Grade Cobalt Wire (Grade 5)",
                    "sku": "SKU-RAW-772",
                    "supplier": "Katanga Cobalt Refineries",
                    "origin": "Kolwezi, CD",
                    "destination": "Austin GigaFactory",
                    "carrier": "Hapag-Lloyd Ocean",
                    "status": "In Transit",
                    "status_color": "tertiary",
                    "eta": "Nov 02, 2026",
                    "progress": 35,
                    "value": "$890,000",
                    "priority": "High",
                    "timeline": [
                        {"time": "Oct 08, 10:00", "title": "Mine Gate Origin Clearance", "desc": "Chain of custody digital stamp verified", "done": True},
                        {"time": "Oct 13, 19:20", "title": "Loaded at Port of Durban", "desc": "Vessel Berlin Express departed", "done": True},
                        {"time": "Oct 28, Expected", "title": "Arrival Port of Houston", "desc": "Offloading at Bayport Container Terminal", "done": False},
                        {"time": "Nov 02, Expected", "title": "Arrival Austin Facility", "desc": "Secure heavy-freight convoy", "done": False}
                    ]
                },
                {
                    "id": "ORD-8930",
                    "item": "Thermal Ceramic Heat Shields (2000C)",
                    "sku": "SKU-AER-919",
                    "supplier": "Nippon Carbon Advanced",
                    "origin": "Yokohama, JP",
                    "destination": "Seattle Aerospace Facility",
                    "carrier": "Nippon Express Air Cargo",
                    "status": "In Transit",
                    "status_color": "tertiary",
                    "eta": "Oct 23, 2026",
                    "progress": 82,
                    "value": "$412,000",
                    "priority": "Medium",
                    "timeline": [
                        {"time": "Oct 17, 11:30", "title": "Picked up Yokohama Works", "desc": "Climate controlled packing", "done": True},
                        {"time": "Oct 18, 20:00", "title": "Tokyo Narita Air Cargo Departed", "desc": "Flight JL-6002", "done": True},
                        {"time": "Oct 19, 14:00", "title": "Cleared US Customs SEA-TAC", "desc": "Inspection cleared with zero duties pending", "done": True},
                        {"time": "Oct 23, Scheduled", "title": "Final Facility Docking", "desc": "Scheduled delivery window 09:00 - 12:00", "done": False}
                    ]
                }
            ]
            for od in orders_data:
                db.add(OrderModel(
                    id=od["id"],
                    item=od["item"],
                    sku=od["sku"],
                    supplier=od["supplier"],
                    origin=od["origin"],
                    destination=od["destination"],
                    carrier=od["carrier"],
                    status=od["status"],
                    status_color=od["status_color"],
                    eta=od["eta"],
                    progress=od["progress"],
                    value=od["value"],
                    priority=od["priority"],
                    timeline_json=json.dumps(od["timeline"])
                ))

        # 3. Seed Inventory
        if not db.query(InventoryModel).first():
            inv_data = [
                {"sku": "SKU-BAT-884", "name": "Lithium-ion Battery Pack (500 kWh)", "category": "Energy Storage", "warehouse": "Chicago Hub (ORD-3)", "on_hand": 1420, "min_safety": 1200, "incoming": 500, "unit_cost": "$245.00", "turnover": "12.4x/yr", "status": "Optimal", "status_color": "tertiary"},
                {"sku": "SKU-SEM-404", "name": "Edge TPU AI Semiconductor Modules", "category": "Microchips", "warehouse": "Munich Assembly Facility", "on_hand": 180, "min_safety": 350, "incoming": 400, "unit_cost": "$1,450.00", "turnover": "18.2x/yr", "status": "Critical Low", "status_color": "error"},
                {"sku": "SKU-RAW-772", "name": "Industrial Grade Cobalt Wire (Grade 5)", "category": "Raw Materials", "warehouse": "Austin GigaFactory", "on_hand": 4200, "min_safety": 3000, "incoming": 2000, "unit_cost": "$89.00", "turnover": "6.8x/yr", "status": "Optimal", "status_color": "tertiary"},
                {"sku": "SKU-MAT-102", "name": "Bio-Polymer Heavy Shipping Pallets", "category": "Packaging", "warehouse": "Rotterdam Europort", "on_hand": 840, "min_safety": 800, "incoming": 1200, "unit_cost": "$42.00", "turnover": "24.1x/yr", "status": "Warning", "status_color": "primary-container"},
                {"sku": "SKU-AER-919", "name": "Thermal Ceramic Heat Shields (2000C)", "category": "Aerospace Components", "warehouse": "Seattle Aerospace Facility", "on_hand": 310, "min_safety": 250, "incoming": 150, "unit_cost": "$920.00", "turnover": "8.4x/yr", "status": "Optimal", "status_color": "tertiary"},
                {"sku": "SKU-ELE-301", "name": "Gallium Nitride Power Inverters 400V", "category": "Power Electronics", "warehouse": "Tokyo East Hub", "on_hand": 620, "min_safety": 900, "incoming": 0, "unit_cost": "$310.00", "turnover": "15.9x/yr", "status": "Warning", "status_color": "primary-container"}
            ]
            for item in inv_data:
                db.add(InventoryModel(**item))

        # 4. Seed Suppliers
        if not db.query(SupplierModel).first():
            sup_data = [
                {"id": "SUP-01", "name": "Shenzhen TechCorp", "location": "Shenzhen, CN", "category": "Energy & Batteries", "vetted": True, "otif": "99.4%", "defect_rate": "0.012%", "trust_score": 98, "active_contracts": 4, "lead_time_days": 14, "avatar": "factory"},
                {"id": "SUP-02", "name": "Nordic Packaging Solutions", "location": "Oslo, NO", "category": "Sustainable Materials", "vetted": True, "otif": "98.1%", "defect_rate": "0.005%", "trust_score": 96, "active_contracts": 2, "lead_time_days": 7, "avatar": "inventory_2"},
                {"id": "SUP-03", "name": "Apex Precision Micro", "location": "Hsinchu, TW", "category": "Semiconductors & AI", "vetted": True, "otif": "96.8%", "defect_rate": "0.024%", "trust_score": 94, "active_contracts": 6, "lead_time_days": 21, "avatar": "memory"},
                {"id": "SUP-04", "name": "Katanga Cobalt Refineries", "location": "Kolwezi, CD", "category": "Raw Metals", "vetted": True, "otif": "94.2%", "defect_rate": "0.040%", "trust_score": 91, "active_contracts": 3, "lead_time_days": 28, "avatar": "shield"},
                {"id": "SUP-05", "name": "Nippon Carbon Advanced", "location": "Yokohama, JP", "category": "Advanced Composites", "vetted": True, "otif": "99.8%", "defect_rate": "0.001%", "trust_score": 99, "active_contracts": 5, "lead_time_days": 10, "avatar": "precision_manufacturing"}
            ]
            for sup in sup_data:
                db.add(SupplierModel(**sup))

        # 5. Seed Approvals
        if not db.query(RestockApprovalModel).first():
            apv_data = [
                {
                    "id": "APV-401",
                    "po_number": "PO-2026-9921",
                    "sku": "SKU-SEM-404",
                    "item": "Edge TPU AI Semiconductor Modules",
                    "qty": 600,
                    "total_cost": "$870,000",
                    "unit_price": "$1,450.00",
                    "supplier": "Apex Precision Micro",
                    "urgency": "Critical",
                    "status": "Pending Authorization",
                    "reason": "Predicted +48% demand surge across European automotive plants in Q4",
                    "financial_impact": "Prevents estimated $4.2M line-down penalties at Munich facility",
                    "confidence_score": "99.4%",
                    "quotes": [
                        {"vendor": "Apex Precision (Preferred)", "price": "$1,450/unit", "leadTime": "12 Days", "reliability": "99.2%", "selected": True},
                        {"vendor": "GlobalSilicon EU", "price": "$1,620/unit", "leadTime": "18 Days", "reliability": "94.0%", "selected": False},
                        {"vendor": "Eastern Micro Foundry", "price": "$1,380/unit", "leadTime": "35 Days", "reliability": "89.5%", "selected": False}
                    ]
                }
            ]
            for a in apv_data:
                quotes = a.pop("quotes")
                db.add(RestockApprovalModel(**a, quotes_json=json.dumps(quotes)))

        # 6. Seed Notifications
        if not db.query(NotificationModel).first():
            notifs = [
                {"id": "NOTIF-1", "title": "Autonomous Action: PO-2026-9921 generated", "time_label": "10m ago", "is_read": False, "notif_type": "ai"},
                {"id": "NOTIF-2", "title": "Port of Yantian export cleared for ORD-8942", "time_label": "42m ago", "is_read": False, "notif_type": "transit"},
                {"id": "NOTIF-3", "title": "Customs declaration review on ORD-8939 at Frankfurt", "time_label": "2h ago", "is_read": False, "notif_type": "alert"}
            ]
            for n in notifs:
                db.add(NotificationModel(**n))

        db.commit()
    finally:
        db.close()
