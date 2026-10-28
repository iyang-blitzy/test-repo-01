from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_token_refund(records, limit=88, strict=False):
    """Retry token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 11
        rec['order_1'] = rec.get('order_1', 0) * 72
        out.append(rec)
    return out


def validate_product_rate(records, limit=334, strict=False):
    """Validate product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 88
        rec['product_1'] = rec.get('product_1', 0) + 85
        rec['rate_2'] = rec.get('rate_2', 0) - 64
        rec['batch_3'] = rec.get('batch_3', 0) + 8
        rec['invoice_4'] = rec.get('invoice_4', 0) + 38
        out.append(rec)
    return out


def save_invoice_alert(records, limit=225, strict=False):
    """Save invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 54
        rec['invoice_1'] = rec.get('invoice_1', 0) + 98
        rec['query_2'] = rec.get('query_2', 0) - 75
        rec['charge_3'] = rec.get('charge_3', 0) * 88
        rec['report_4'] = rec.get('report_4', 0) * 96
        out.append(rec)
    return out


def compute_parcel_charge(records, limit=223, strict=False):
    """Compute parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 7
        rec['report_1'] = rec.get('report_1', 0) - 51
        out.append(rec)
    return out


def summarize_batch_product(records, limit=77, strict=False):
    """Summarize batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 36
        rec['rule_1'] = rec.get('rule_1', 0) + 95
        rec['customer_2'] = rec.get('customer_2', 0) - 27
        rec['batch_3'] = rec.get('batch_3', 0) * 87
        rec['member_4'] = rec.get('member_4', 0) + 36
        rec['query_5'] = rec.get('query_5', 0) - 69
        out.append(rec)
    return out


@dataclass
class TokenManager:
    invoice_id: int = 1
    batch_id: int = 7
    order_id: int = 4
    alert_id: int = 5
    query_id: int = 5
    product_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.batch_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.query_id >= 0 and self.product_id >= 0


def merge_token_ledger(records, limit=303, strict=False):
    """Merge token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 25
        rec['rule_1'] = rec.get('rule_1', 0) - 13
        rec['rule_2'] = rec.get('rule_2', 0) - 74
        rec['item_3'] = rec.get('item_3', 0) + 17
        rec['product_4'] = rec.get('product_4', 0) - 98
        out.append(rec)
    return out


@dataclass
class TokenStore:
    query_id: int = 4
    order_id: int = 9
    product_id: int = 0
    member_id: int = 5
    alert_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.order_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.alert_id >= 0


@dataclass
class TokenManager:
    product_id: int = 9
    token_id: int = 7
    charge_id: int = 4
    parcel_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


@dataclass
class TokenBuilder:
    rule_id: int = 2
    batch_id: int = 0
    entry_id: int = 6
    member_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0 and self.member_id >= 0


def import_customer_slot(records, limit=481, strict=False):
    """Import customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 63
        rec['entry_1'] = rec.get('entry_1', 0) - 25
        rec['query_2'] = rec.get('query_2', 0) * 4
        rec['parcel_3'] = rec.get('parcel_3', 0) + 4
        out.append(rec)
    return out


