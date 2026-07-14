from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if isinstance(date_string, datetime):
        return date_string
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_customers(
    request: Request,
    db: Session,
):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def get_payments(
    request: Request,
    db: Session,
):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_enquiries(
    request: Request,
    db: Session,
):

    query = db.query(models.Enquiries)

    enquiries_all = query.all()
    enquiries_all = (
        [new_data.to_dict() for new_data in enquiries_all]
        if enquiries_all
        else enquiries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enquiries_all": enquiries_all},
    }
    return res


async def get_appointments(
    request: Request,
    db: Session,
):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def get_invoices(
    request: Request,
    db: Session,
):

    query = db.query(models.Invoices)

    invoices_all = query.all()
    invoices_all = (
        [new_data.to_dict() for new_data in invoices_all]
        if invoices_all
        else invoices_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_all": invoices_all},
    }
    return res


async def get_shop_orders(
    request: Request,
    db: Session,
):

    query = db.query(models.ShopOrders)

    shop_orders_all = query.all()
    shop_orders_all = (
        [new_data.to_dict() for new_data in shop_orders_all]
        if shop_orders_all
        else shop_orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_orders_all": shop_orders_all},
    }
    return res


async def get_message_templates(
    request: Request,
    db: Session,
):

    query = db.query(models.MessageTemplates)

    message_templates_all = query.all()
    message_templates_all = (
        [new_data.to_dict() for new_data in message_templates_all]
        if message_templates_all
        else message_templates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"message_templates_all": message_templates_all},
    }
    return res


async def get_customers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def post_customers(
    request: Request,
    db: Session,
    raw_data: schemas.PostCustomers,
):
    name: str = raw_data.name
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    balance_due: float = raw_data.balance_due
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "phone": phone,
        "address": address,
        "balance_due": balance_due,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def put_customers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCustomersId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    balance_due: float = raw_data.balance_due
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "balance_due": balance_due,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()

        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def delete_customers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_payments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    invoice_id: Union[int, float] = raw_data.invoice_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    payment_date_dt: str = convert_to_datetime(raw_data.payment_date_dt)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "amount": amount,
        "invoice_id": invoice_id,
        "created_at_dt": created_at_dt,
        "payment_method": payment_method,
        "payment_date_dt": payment_date_dt,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsId,
):
    id: str = raw_data.id
    invoice_id: Union[int, float] = raw_data.invoice_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    payment_date_dt: str = convert_to_datetime(raw_data.payment_date_dt)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "amount": amount,
            "invoice_id": invoice_id,
            "created_at_dt": created_at_dt,
            "payment_method": payment_method,
            "payment_date_dt": payment_date_dt,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_enquiries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Enquiries)
    query = query.filter(and_(models.Enquiries.id == id))

    enquiries_one = query.first()

    enquiries_one = (
        (
            enquiries_one.to_dict()
            if hasattr(enquiries_one, "to_dict")
            else vars(enquiries_one)
        )
        if enquiries_one
        else enquiries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enquiries_one": enquiries_one},
    }
    return res


async def post_enquiries(
    request: Request,
    db: Session,
    raw_data: schemas.PostEnquiries,
):
    customer_id: Union[int, float] = raw_data.customer_id
    description: str = raw_data.description
    source: str = raw_data.source
    status: str = raw_data.status
    follow_up_dt: str = convert_to_datetime(raw_data.follow_up_dt)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "notes": notes,
        "source": source,
        "status": status,
        "customer_id": customer_id,
        "description": description,
        "follow_up_dt": follow_up_dt,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_enquiries = models.Enquiries(**record_to_be_added)
    db.add(new_enquiries)
    db.commit()
    db.refresh(new_enquiries)
    enquiries_inserted_record = new_enquiries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enquiries_inserted_record": enquiries_inserted_record},
    }
    return res


async def put_enquiries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEnquiriesId,
):
    id: str = raw_data.id
    customer_id: Union[int, float] = raw_data.customer_id
    description: str = raw_data.description
    source: str = raw_data.source
    status: str = raw_data.status
    follow_up_dt: str = convert_to_datetime(raw_data.follow_up_dt)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Enquiries)
    query = query.filter(and_(models.Enquiries.id == id))
    enquiries_edited_record = query.first()

    if enquiries_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "source": source,
            "status": status,
            "customer_id": customer_id,
            "description": description,
            "follow_up_dt": follow_up_dt,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(enquiries_edited_record, key, value)

        db.commit()

        db.refresh(enquiries_edited_record)

        enquiries_edited_record = (
            enquiries_edited_record.to_dict()
            if hasattr(enquiries_edited_record, "to_dict")
            else vars(enquiries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enquiries_edited_record": enquiries_edited_record},
    }
    return res


async def delete_enquiries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Enquiries)
    query = query.filter(and_(models.Enquiries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enquiries_deleted = record_to_delete.to_dict()
    else:
        enquiries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enquiries_deleted": enquiries_deleted},
    }
    return res


async def get_shop_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ShopOrders)
    query = query.filter(and_(models.ShopOrders.id == id))

    shop_orders_one = query.first()

    shop_orders_one = (
        (
            shop_orders_one.to_dict()
            if hasattr(shop_orders_one, "to_dict")
            else vars(shop_orders_one)
        )
        if shop_orders_one
        else shop_orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_orders_one": shop_orders_one},
    }
    return res


async def post_shop_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostShopOrders,
):
    customer_id: Union[int, float] = raw_data.customer_id
    appointment_id: Union[int, float] = raw_data.appointment_id
    items_json: str = raw_data.items_json
    total_amount: float = raw_data.total_amount
    advance_paid: float = raw_data.advance_paid
    balance_due: float = raw_data.balance_due
    status: str = raw_data.status
    delivery_date_dt: str = convert_to_datetime(raw_data.delivery_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "items_json": items_json,
        "balance_due": balance_due,
        "customer_id": customer_id,
        "advance_paid": advance_paid,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "appointment_id": appointment_id,
        "delivery_date_dt": delivery_date_dt,
    }
    new_shop_orders = models.ShopOrders(**record_to_be_added)
    db.add(new_shop_orders)
    db.commit()
    db.refresh(new_shop_orders)
    shop_orders_inserted_record = new_shop_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_orders_inserted_record": shop_orders_inserted_record},
    }
    return res


async def put_shop_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutShopOrdersId,
):
    id: str = raw_data.id
    customer_id: Union[int, float] = raw_data.customer_id
    appointment_id: Union[int, float] = raw_data.appointment_id
    items_json: str = raw_data.items_json
    total_amount: float = raw_data.total_amount
    advance_paid: float = raw_data.advance_paid
    balance_due: float = raw_data.balance_due
    status: str = raw_data.status
    delivery_date_dt: str = convert_to_datetime(raw_data.delivery_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.ShopOrders)
    query = query.filter(and_(models.ShopOrders.id == id))
    shop_orders_edited_record = query.first()

    if shop_orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "items_json": items_json,
            "balance_due": balance_due,
            "customer_id": customer_id,
            "advance_paid": advance_paid,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "appointment_id": appointment_id,
            "delivery_date_dt": delivery_date_dt,
        }.items():
            setattr(shop_orders_edited_record, key, value)

        db.commit()

        db.refresh(shop_orders_edited_record)

        shop_orders_edited_record = (
            shop_orders_edited_record.to_dict()
            if hasattr(shop_orders_edited_record, "to_dict")
            else vars(shop_orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_orders_edited_record": shop_orders_edited_record},
    }
    return res


async def delete_shop_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ShopOrders)
    query = query.filter(and_(models.ShopOrders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        shop_orders_deleted = record_to_delete.to_dict()
    else:
        shop_orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shop_orders_deleted": shop_orders_deleted},
    }
    return res


async def get_appointments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def post_appointments(
    request: Request,
    db: Session,
    raw_data: schemas.PostAppointments,
):
    customer_id: Union[int, float] = raw_data.customer_id
    purpose: str = raw_data.purpose
    start_dt: str = convert_to_datetime(raw_data.start_dt)
    status: str = raw_data.status
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "purpose": purpose,
        "start_dt": start_dt,
        "customer_id": customer_id,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def put_appointments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAppointmentsId,
):
    id: str = raw_data.id
    customer_id: Union[int, float] = raw_data.customer_id
    purpose: str = raw_data.purpose
    start_dt: str = convert_to_datetime(raw_data.start_dt)
    status: str = raw_data.status
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "purpose": purpose,
            "start_dt": start_dt,
            "customer_id": customer_id,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()

        db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def delete_appointments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJwZ292ZXJkYW5nb3ZlcmRhbkBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICJkOTY1MDBjY2JlYzM0MDY0ODg0NTg0ZGNiYmYwYWU2MyIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJQIC5nb3ZlcmRhbkdvdmVyZGFuIiwgInNpZ251cF9xdWVzdGlvbiI6IDMsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzg0NjMyMjg0LCAiZXhwaXJ5X3RpbWUiOiAxNzg0NjMyMjg0fUWKz46z4jvhn1jsvndpxioklRa299EaNQ-YMEIkZTWEiwv3HJYebhI50ZcxcVMnaeAW0H9aFTuj4l36tQNfAAo",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_a2e13e3011e14e41955aa768f075de31",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_message_templates_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MessageTemplates)
    query = query.filter(and_(models.MessageTemplates.id == id))

    message_templates_one = query.first()

    message_templates_one = (
        (
            message_templates_one.to_dict()
            if hasattr(message_templates_one, "to_dict")
            else vars(message_templates_one)
        )
        if message_templates_one
        else message_templates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"message_templates_one": message_templates_one},
    }
    return res


async def post_message_templates(
    request: Request,
    db: Session,
    raw_data: schemas.PostMessageTemplates,
):
    template_name: str = raw_data.template_name
    content: str = raw_data.content
    purpose: str = raw_data.purpose
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "purpose": purpose,
        "created_at_dt": created_at_dt,
        "template_name": template_name,
    }
    new_message_templates = models.MessageTemplates(**record_to_be_added)
    db.add(new_message_templates)
    db.commit()
    db.refresh(new_message_templates)
    message_templates_inserted_record = new_message_templates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "message_templates_inserted_record": message_templates_inserted_record
        },
    }
    return res


async def put_message_templates_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMessageTemplatesId,
):
    id: str = raw_data.id
    template_name: str = raw_data.template_name
    content: str = raw_data.content
    purpose: str = raw_data.purpose
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MessageTemplates)
    query = query.filter(and_(models.MessageTemplates.id == id))
    message_templates_edited_record = query.first()

    if message_templates_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "purpose": purpose,
            "created_at_dt": created_at_dt,
            "template_name": template_name,
        }.items():
            setattr(message_templates_edited_record, key, value)

        db.commit()

        db.refresh(message_templates_edited_record)

        message_templates_edited_record = (
            message_templates_edited_record.to_dict()
            if hasattr(message_templates_edited_record, "to_dict")
            else vars(message_templates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"message_templates_edited_record": message_templates_edited_record},
    }
    return res


async def delete_message_templates_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MessageTemplates)
    query = query.filter(and_(models.MessageTemplates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        message_templates_deleted = record_to_delete.to_dict()
    else:
        message_templates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"message_templates_deleted": message_templates_deleted},
    }
    return res


async def get_invoices_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Invoices)
    query = query.filter(and_(models.Invoices.id == id))

    invoices_one = query.first()

    invoices_one = (
        (
            invoices_one.to_dict()
            if hasattr(invoices_one, "to_dict")
            else vars(invoices_one)
        )
        if invoices_one
        else invoices_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_one": invoices_one},
    }
    return res


async def post_invoices(
    request: Request,
    db: Session,
    raw_data: schemas.PostInvoices,
):
    order_id: Union[int, float] = raw_data.order_id
    invoice_number: str = raw_data.invoice_number
    line_items_json: str = raw_data.line_items_json
    subtotal: float = raw_data.subtotal
    gst_amount: float = raw_data.gst_amount
    total_amount: float = raw_data.total_amount
    amount_paid: float = raw_data.amount_paid
    amount_pending: float = raw_data.amount_pending
    payment_status: str = raw_data.payment_status
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    pdf_url: str = raw_data.pdf_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "pdf_url": pdf_url,
        "order_id": order_id,
        "subtotal": subtotal,
        "gst_amount": gst_amount,
        "amount_paid": amount_paid,
        "due_date_dt": due_date_dt,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "amount_pending": amount_pending,
        "invoice_number": invoice_number,
        "payment_status": payment_status,
        "line_items_json": line_items_json,
    }
    new_invoices = models.Invoices(**record_to_be_added)
    db.add(new_invoices)
    db.commit()
    db.refresh(new_invoices)
    invoices_inserted_record = new_invoices.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_inserted_record": invoices_inserted_record},
    }
    return res


async def put_invoices_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutInvoicesId,
):
    id: str = raw_data.id
    order_id: Union[int, float] = raw_data.order_id
    invoice_number: str = raw_data.invoice_number
    line_items_json: str = raw_data.line_items_json
    subtotal: float = raw_data.subtotal
    gst_amount: float = raw_data.gst_amount
    total_amount: float = raw_data.total_amount
    amount_paid: float = raw_data.amount_paid
    amount_pending: float = raw_data.amount_pending
    payment_status: str = raw_data.payment_status
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    pdf_url: str = raw_data.pdf_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Invoices)
    query = query.filter(and_(models.Invoices.id == id))
    invoices_edited_record = query.first()

    if invoices_edited_record:
        for key, value in {
            "id": id,
            "pdf_url": pdf_url,
            "order_id": order_id,
            "subtotal": subtotal,
            "gst_amount": gst_amount,
            "amount_paid": amount_paid,
            "due_date_dt": due_date_dt,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "amount_pending": amount_pending,
            "invoice_number": invoice_number,
            "payment_status": payment_status,
            "line_items_json": line_items_json,
        }.items():
            setattr(invoices_edited_record, key, value)

        db.commit()

        db.refresh(invoices_edited_record)

        invoices_edited_record = (
            invoices_edited_record.to_dict()
            if hasattr(invoices_edited_record, "to_dict")
            else vars(invoices_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_edited_record": invoices_edited_record},
    }
    return res


async def delete_invoices_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Invoices)
    query = query.filter(and_(models.Invoices.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        invoices_deleted = record_to_delete.to_dict()
    else:
        invoices_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"invoices_deleted": invoices_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """_VeGZqAS00N2PYYB3vnxCSBQeezI5BIvVKie4EjO2W8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """_VeGZqAS00N2PYYB3vnxCSBQeezI5BIvVKie4EjO2W8=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """_VeGZqAS00N2PYYB3vnxCSBQeezI5BIvVKie4EjO2W8="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
