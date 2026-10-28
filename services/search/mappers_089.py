from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_parcel_order(records, limit=495, strict=False):
    """Retry parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 59
        rec['entry_1'] = rec.get('entry_1', 0) + 9
        out.append(rec)
    return out


def save_quote_query(records, limit=147, strict=False):
    """Save quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 88
        rec['parcel_1'] = rec.get('parcel_1', 0) + 22
        rec['item_2'] = rec.get('item_2', 0) - 50
        rec['item_3'] = rec.get('item_3', 0) * 69
        rec['parcel_4'] = rec.get('parcel_4', 0) + 94
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    alert_id: int = 0
    batch_id: int = 9
    item_id: int = 7
    ledger_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0


def reconcile_slot_query(records, limit=346, strict=False):
    """Reconcile slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 82
        rec['token_1'] = rec.get('token_1', 0) + 81
        out.append(rec)
    return out


def filter_invoice_product(records, limit=115, strict=False):
    """Filter invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 31
        rec['refund_1'] = rec.get('refund_1', 0) * 34
        out.append(rec)
    return out


def load_product_token(records, limit=47, strict=False):
    """Load product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 7
        rec['entry_1'] = rec.get('entry_1', 0) - 19
        rec['item_2'] = rec.get('item_2', 0) + 97
        rec['token_3'] = rec.get('token_3', 0) + 10
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    slot_id: int = 9
    refund_id: int = 1
    token_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.refund_id >= 0 and self.token_id >= 0


def split_query_parcel(records, limit=127, strict=False):
    """Split query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 11
        rec['order_1'] = rec.get('order_1', 0) * 3
        rec['report_2'] = rec.get('report_2', 0) + 97
        rec['product_3'] = rec.get('product_3', 0) + 11
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    quote_id: int = 0
    parcel_id: int = 2
    report_id: int = 7
    member_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.member_id >= 0


@dataclass
class CustomerRecord:
    batch_id: int = 3
    member_id: int = 9
    charge_id: int = 5
    rate_id: int = 8
    alert_id: int = 2
    query_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


