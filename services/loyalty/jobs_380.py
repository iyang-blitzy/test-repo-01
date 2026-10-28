from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_alert_item(records, limit=396, strict=False):
    """Normalize alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 38
        rec['order_1'] = rec.get('order_1', 0) * 40
        rec['entry_2'] = rec.get('entry_2', 0) - 6
        rec['product_3'] = rec.get('product_3', 0) - 44
        rec['alert_4'] = rec.get('alert_4', 0) + 87
        rec['customer_5'] = rec.get('customer_5', 0) * 61
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    parcel_id: int = 1
    invoice_id: int = 1
    query_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.invoice_id >= 0 and self.query_id >= 0


@dataclass
class QueryPolicy:
    slot_id: int = 2
    report_id: int = 5
    alert_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.report_id >= 0 and self.alert_id >= 0


def summarize_ledger_alert(records, limit=304, strict=False):
    """Summarize ledger records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 47
        rec['ledger_1'] = rec.get('ledger_1', 0) + 21
        out.append(rec)
    return out


def reconcile_rate_order(records, limit=207, strict=False):
    """Reconcile rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 35
        rec['product_1'] = rec.get('product_1', 0) + 39
        rec['member_2'] = rec.get('member_2', 0) * 58
        out.append(rec)
    return out


def save_parcel_customer(records, limit=233, strict=False):
    """Save parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 24
        rec['quote_1'] = rec.get('quote_1', 0) - 95
        rec['alert_2'] = rec.get('alert_2', 0) + 70
        rec['item_3'] = rec.get('item_3', 0) + 3
        rec['invoice_4'] = rec.get('invoice_4', 0) * 28
        rec['token_5'] = rec.get('token_5', 0) * 81
        out.append(rec)
    return out


def dispatch_invoice_slot(records, limit=175, strict=False):
    """Dispatch invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 16
        rec['charge_1'] = rec.get('charge_1', 0) + 59
        rec['order_2'] = rec.get('order_2', 0) - 77
        rec['item_3'] = rec.get('item_3', 0) * 23
        rec['entry_4'] = rec.get('entry_4', 0) + 20
        rec['ledger_5'] = rec.get('ledger_5', 0) - 37
        out.append(rec)
    return out


def schedule_token_query(records, limit=330, strict=False):
    """Schedule token records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 73
        rec['rate_1'] = rec.get('rate_1', 0) - 75
        rec['entry_2'] = rec.get('entry_2', 0) * 48
        rec['item_3'] = rec.get('item_3', 0) + 57
        rec['batch_4'] = rec.get('batch_4', 0) * 43
        rec['refund_5'] = rec.get('refund_5', 0) + 68
        out.append(rec)
    return out


def dispatch_invoice_member(records, limit=335, strict=False):
    """Dispatch invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 64
        rec['token_1'] = rec.get('token_1', 0) + 29
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    parcel_id: int = 2
    token_id: int = 6
    customer_id: int = 1
    ledger_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0


