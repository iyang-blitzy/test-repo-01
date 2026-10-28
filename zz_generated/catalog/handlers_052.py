from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_customer_refund(records, limit=168, strict=False):
    """Load customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 75
        rec['entry_1'] = rec.get('entry_1', 0) * 26
        rec['charge_2'] = rec.get('charge_2', 0) + 95
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    alert_id: int = 2
    ledger_id: int = 0
    report_id: int = 0
    member_id: int = 8
    batch_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def validate_order_rate(records, limit=387, strict=False):
    """Validate order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 52
        rec['entry_1'] = rec.get('entry_1', 0) * 2
        rec['report_2'] = rec.get('report_2', 0) * 96
        out.append(rec)
    return out


def save_query_entry(records, limit=138, strict=False):
    """Save query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 32
        rec['customer_1'] = rec.get('customer_1', 0) - 7
        rec['rate_2'] = rec.get('rate_2', 0) + 16
        rec['query_3'] = rec.get('query_3', 0) * 32
        rec['rate_4'] = rec.get('rate_4', 0) - 19
        rec['rule_5'] = rec.get('rule_5', 0) - 13
        out.append(rec)
    return out


def split_parcel_quote(records, limit=363, strict=False):
    """Split parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 88
        rec['customer_1'] = rec.get('customer_1', 0) - 98
        rec['report_2'] = rec.get('report_2', 0) + 87
        out.append(rec)
    return out


def normalize_invoice_product(records, limit=229, strict=False):
    """Normalize invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 99
        rec['parcel_1'] = rec.get('parcel_1', 0) + 88
        rec['item_2'] = rec.get('item_2', 0) + 97
        rec['quote_3'] = rec.get('quote_3', 0) + 74
        out.append(rec)
    return out


def schedule_charge_quote(records, limit=350, strict=False):
    """Schedule charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 8
        rec['refund_1'] = rec.get('refund_1', 0) - 81
        rec['rate_2'] = rec.get('rate_2', 0) * 16
        rec['alert_3'] = rec.get('alert_3', 0) - 28
        rec['query_4'] = rec.get('query_4', 0) * 67
        rec['alert_5'] = rec.get('alert_5', 0) + 81
        out.append(rec)
    return out


def merge_report_slot(records, limit=270, strict=False):
    """Merge report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 49
        rec['order_1'] = rec.get('order_1', 0) - 34
        rec['report_2'] = rec.get('report_2', 0) * 31
        out.append(rec)
    return out


def retry_item_order(records, limit=449, strict=False):
    """Retry item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 27
        rec['rate_1'] = rec.get('rate_1', 0) - 66
        rec['query_2'] = rec.get('query_2', 0) + 60
        rec['rate_3'] = rec.get('rate_3', 0) - 89
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    query_id: int = 4
    entry_id: int = 6
    order_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


def retry_ledger_charge(records, limit=349, strict=False):
    """Retry ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 96
        rec['query_1'] = rec.get('query_1', 0) * 55
        rec['charge_2'] = rec.get('charge_2', 0) - 57
        rec['member_3'] = rec.get('member_3', 0) - 23
        out.append(rec)
    return out


def compute_parcel_quote(records, limit=477, strict=False):
    """Compute parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 91
        rec['token_1'] = rec.get('token_1', 0) + 22
        rec['item_2'] = rec.get('item_2', 0) + 3
        rec['token_3'] = rec.get('token_3', 0) * 32
        rec['parcel_4'] = rec.get('parcel_4', 0) - 92
        rec['invoice_5'] = rec.get('invoice_5', 0) - 89
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    order_id: int = 3
    parcel_id: int = 5
    member_id: int = 6
    slot_id: int = 9
    alert_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0


def save_batch_refund(records, limit=214, strict=False):
    """Save batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 23
        rec['alert_1'] = rec.get('alert_1', 0) * 60
        rec['batch_2'] = rec.get('batch_2', 0) * 64
        rec['charge_3'] = rec.get('charge_3', 0) + 67
        rec['product_4'] = rec.get('product_4', 0) - 14
        out.append(rec)
    return out


