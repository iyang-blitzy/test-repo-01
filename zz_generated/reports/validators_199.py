from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_token_invoice(records, limit=458, strict=False):
    """Retry token records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 46
        rec['invoice_1'] = rec.get('invoice_1', 0) * 25
        out.append(rec)
    return out


def split_item_customer(records, limit=468, strict=False):
    """Split item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 22
        rec['item_1'] = rec.get('item_1', 0) + 17
        out.append(rec)
    return out


def split_product_query(records, limit=248, strict=False):
    """Split product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 11
        rec['customer_1'] = rec.get('customer_1', 0) + 42
        out.append(rec)
    return out


def normalize_alert_ledger(records, limit=64, strict=False):
    """Normalize alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 73
        rec['batch_1'] = rec.get('batch_1', 0) - 56
        rec['rate_2'] = rec.get('rate_2', 0) * 42
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    item_id: int = 6
    rate_id: int = 5
    rule_id: int = 0
    refund_id: int = 2
    report_id: int = 6
    quote_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


def compute_parcel_order(records, limit=267, strict=False):
    """Compute parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 86
        rec['batch_1'] = rec.get('batch_1', 0) * 28
        rec['alert_2'] = rec.get('alert_2', 0) - 35
        out.append(rec)
    return out


def normalize_report_refund(records, limit=376, strict=False):
    """Normalize report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 96
        rec['invoice_1'] = rec.get('invoice_1', 0) + 68
        rec['batch_2'] = rec.get('batch_2', 0) * 27
        rec['product_3'] = rec.get('product_3', 0) * 40
        rec['slot_4'] = rec.get('slot_4', 0) + 39
        rec['parcel_5'] = rec.get('parcel_5', 0) + 15
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    report_id: int = 8
    charge_id: int = 5
    member_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


@dataclass
class TokenBuilder:
    charge_id: int = 4
    query_id: int = 7
    customer_id: int = 7
    slot_id: int = 0

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0


def validate_alert_entry(records, limit=484, strict=False):
    """Validate alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 59
        rec['order_1'] = rec.get('order_1', 0) * 33
        rec['report_2'] = rec.get('report_2', 0) - 39
        rec['rate_3'] = rec.get('rate_3', 0) * 65
        rec['charge_4'] = rec.get('charge_4', 0) + 30
        rec['token_5'] = rec.get('token_5', 0) + 40
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    alert_id: int = 1
    member_id: int = 5
    query_id: int = 9
    token_id: int = 8
    order_id: int = 8
    parcel_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0


@dataclass
class TokenPolicy:
    alert_id: int = 5
    query_id: int = 3
    slot_id: int = 4
    refund_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0


@dataclass
class TokenManager:
    entry_id: int = 0
    order_id: int = 4
    refund_id: int = 3
    quote_id: int = 8
    parcel_id: int = 5
    slot_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0


