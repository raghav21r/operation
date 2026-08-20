import random
from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import OrderModel, RestockApprovalModel, NotificationModel, PaymentTransactionModel
from backend.schemas import (
    PaymentCaptureRequest,
    PaymentCaptureResponse,
    PaymentTransactionResponse,
    PaymentConfigResponse
)

router = APIRouter(prefix="/api/payments", tags=["B2B Payments & Settlement"])

@router.get("/config", response_model=PaymentConfigResponse)
def get_payment_config():
    """Returns gateway configuration, test keys, and escrow contract endpoints."""
    return PaymentConfigResponse(
        gateway="Razorpay Enterprise B2B Engine",
        key_id="rzp_test_TRvxs42XlaI4PB",
        currency="INR",
        supported_methods=["razorpay", "ach", "smart_escrow"],
        escrow_smart_contract="0x71C8492InstitutionalVault",
        status="ONLINE"
    )

@router.get("/transactions", response_model=List[PaymentTransactionResponse])
def list_payment_transactions(limit: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    """Returns historical list of payment settlement and escrow transactions."""
    txns = db.query(PaymentTransactionModel).order_by(PaymentTransactionModel.created_at.desc()).limit(limit).all()
    return txns

@router.post("/capture", response_model=PaymentCaptureResponse)
def capture_payment(req: PaymentCaptureRequest, db: Session = Depends(get_db)):
    """
    Captures payment from Razorpay SDK, ACH transfer, or Smart Escrow contract,
    updates order/restock status in database, and notifies executive desk.
    """
    amount_standard = round(req.amount / 100.0, 2)
    vendor_name = req.vendor or "Apex Precision Machining Ltd."
    invoice_ref = req.invoice_ref or "#INV-2026-8942-AP"
    status_label = "CAPTURED" if req.method == "razorpay" else ("SETTLED" if req.method == "ach" else "ESCROW_LOCKED")

    # 1. Update matching order if present
    if req.order_id:
        order = db.query(OrderModel).filter(OrderModel.id == req.order_id).first()
        if order:
            order.status = "In Transit (Paid & Escrowed)"
            order.status_color = "tertiary"

    # 2. Update matching Restock Approval PO if present
    if req.po_number:
        approval = db.query(RestockApprovalModel).filter(RestockApprovalModel.po_number == req.po_number).first()
        if approval:
            approval.status = "Authorized & Settled (Paid)"

    # 3. Store Payment Transaction in SQLite Database
    txn_record = PaymentTransactionModel(
        id=req.payment_id,
        order_id=req.order_id,
        po_number=req.po_number,
        amount=amount_standard,
        currency=req.currency,
        method=req.method or "razorpay",
        vendor=vendor_name,
        invoice_ref=invoice_ref,
        status=status_label,
        erp_synced=True,
        created_at=datetime.utcnow()
    )
    # Check if transaction ID already exists to avoid primary key clash on repeats
    existing_txn = db.query(PaymentTransactionModel).filter(PaymentTransactionModel.id == req.payment_id).first()
    if not existing_txn:
        db.add(txn_record)

    # 4. Add Notification Alert to System
    channel_display = "Razorpay API" if req.method == "razorpay" else ("ACH Wire" if req.method == "ach" else "Smart Escrow Vault")
    db.add(NotificationModel(
        id=f"NOTIF-{random.randint(1000, 9999)}",
        title=f"Payment Settled: {req.payment_id} for ${amount_standard:,.2f} via {channel_display}",
        time_label="Just now",
        is_read=False,
        notif_type="ai",
        created_at=datetime.utcnow()
    ))

    db.commit()

    return PaymentCaptureResponse(
        id=req.payment_id,
        status=status_label,
        amount=amount_standard,
        currency=req.currency,
        vendor=vendor_name,
        invoice_ref=invoice_ref,
        erp_synced=True,
        timestamp=datetime.utcnow().isoformat()
    )
