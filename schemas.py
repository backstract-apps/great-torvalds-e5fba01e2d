from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Appointments(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    purpose: str
    start_dt: Any
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAppointments(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    purpose: str
    start_dt: Any
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    name: str
    phone: str
    email: Optional[str]=None
    address: Optional[str]=None
    balance_due: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCustomers(BaseModel):
    name: str
    phone: str
    email: Optional[str]=None
    address: Optional[str]=None
    balance_due: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Enquiries(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    description: str
    source: str
    status: str
    follow_up_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadEnquiries(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    description: str
    source: str
    status: str
    follow_up_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Invoices(BaseModel):
    order_id: Optional[Union[int, float]]=None
    invoice_number: str
    line_items_json: str
    subtotal: float
    gst_amount: float
    total_amount: float
    amount_paid: Optional[float]=None
    amount_pending: float
    payment_status: str
    due_date_dt: Optional[Any]=None
    pdf_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadInvoices(BaseModel):
    order_id: Optional[Union[int, float]]=None
    invoice_number: str
    line_items_json: str
    subtotal: float
    gst_amount: float
    total_amount: float
    amount_paid: Optional[float]=None
    amount_pending: float
    payment_status: str
    due_date_dt: Optional[Any]=None
    pdf_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MessageTemplates(BaseModel):
    template_name: str
    content: str
    purpose: str
    created_at_dt: Optional[Any]=None


class ReadMessageTemplates(BaseModel):
    template_name: str
    content: str
    purpose: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    invoice_id: Optional[Union[int, float]]=None
    amount: float
    payment_method: str
    payment_date_dt: Any
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    invoice_id: Optional[Union[int, float]]=None
    amount: float
    payment_method: str
    payment_date_dt: Any
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ShopOrders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    appointment_id: Optional[Union[int, float]]=None
    items_json: str
    total_amount: float
    advance_paid: Optional[float]=None
    balance_due: float
    status: str
    delivery_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadShopOrders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    appointment_id: Optional[Union[int, float]]=None
    items_json: str
    total_amount: float
    advance_paid: Optional[float]=None
    balance_due: float
    status: str
    delivery_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCustomers(BaseModel):
    name: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=20)
    email: Optional[str]=None
    address: Optional[str]=None
    balance_due: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=20)
    email: Optional[str]=None
    address: Optional[str]=None
    balance_due: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    invoice_id: Optional[Union[int, float]]=None
    amount: Any = Field(...)
    payment_method: str = Field(..., max_length=50)
    payment_date_dt: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    invoice_id: Optional[Union[int, float]]=None
    amount: Any = Field(...)
    payment_method: str = Field(..., max_length=50)
    payment_date_dt: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnquiries(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    description: str = Field(..., max_length=100)
    source: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    follow_up_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEnquiriesId(BaseModel):
    id: str = Field(..., max_length=100)
    customer_id: Optional[Union[int, float]]=None
    description: str = Field(..., max_length=100)
    source: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    follow_up_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostShopOrders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    appointment_id: Optional[Union[int, float]]=None
    items_json: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    advance_paid: Optional[Any]=None
    balance_due: Any = Field(...)
    status: str = Field(..., max_length=50)
    delivery_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutShopOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    customer_id: Optional[Union[int, float]]=None
    appointment_id: Optional[Union[int, float]]=None
    items_json: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    advance_paid: Optional[Any]=None
    balance_due: Any = Field(...)
    status: str = Field(..., max_length=50)
    delivery_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    purpose: str = Field(..., max_length=255)
    start_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=50)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: str = Field(..., max_length=100)
    customer_id: Optional[Union[int, float]]=None
    purpose: str = Field(..., max_length=255)
    start_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=50)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessageTemplates(BaseModel):
    template_name: str = Field(..., max_length=100)
    content: str = Field(..., max_length=100)
    purpose: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessageTemplatesId(BaseModel):
    id: str = Field(..., max_length=100)
    template_name: str = Field(..., max_length=100)
    content: str = Field(..., max_length=100)
    purpose: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInvoices(BaseModel):
    order_id: Optional[Union[int, float]]=None
    invoice_number: str = Field(..., max_length=100)
    line_items_json: str = Field(..., max_length=100)
    subtotal: Any = Field(...)
    gst_amount: Any = Field(...)
    total_amount: Any = Field(...)
    amount_paid: Optional[Any]=None
    amount_pending: Any = Field(...)
    payment_status: str = Field(..., max_length=50)
    due_date_dt: Optional[str]=None
    pdf_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInvoicesId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Optional[Union[int, float]]=None
    invoice_number: str = Field(..., max_length=100)
    line_items_json: str = Field(..., max_length=100)
    subtotal: Any = Field(...)
    gst_amount: Any = Field(...)
    total_amount: Any = Field(...)
    amount_paid: Optional[Any]=None
    amount_pending: Any = Field(...)
    payment_status: str = Field(..., max_length=50)
    due_date_dt: Optional[str]=None
    pdf_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEnquiriesIdQueryParams(BaseModel):
    """Query parameter validation for get_enquiries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEnquiriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_enquiries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShopOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_shop_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShopOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_shop_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessageTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_message_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessageTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_message_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInvoicesIdQueryParams(BaseModel):
    """Query parameter validation for get_invoices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInvoicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_invoices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
