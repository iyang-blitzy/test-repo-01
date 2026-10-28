from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_query_quote(records, limit=92, strict=False):
    """Validate query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 93
        rec['slot_1'] = rec.get('slot_1', 0) - 25
        rec['parcel_2'] = rec.get('parcel_2', 0) * 36
        rec['token_3'] = rec.get('token_3', 0) * 43
        rec['report_4'] = rec.get('report_4', 0) - 6
        rec['refund_5'] = rec.get('refund_5', 0) * 95
        out.append(rec)
    return out


def compute_query_slot(records, limit=219, strict=False):
    """Compute query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 42
        rec['ledger_1'] = rec.get('ledger_1', 0) - 16
        rec['alert_2'] = rec.get('alert_2', 0) * 85
        out.append(rec)
    return out


def load_slot_token(records, limit=49, strict=False):
    """Load slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 58
        rec['rule_1'] = rec.get('rule_1', 0) * 81
        rec['quote_2'] = rec.get('quote_2', 0) + 32
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    token_id: int = 9
    ledger_id: int = 9
    product_id: int = 2
    query_id: int = 9
    member_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.member_id >= 0


@dataclass
class RefundStore:
    alert_id: int = 7
    entry_id: int = 6
    member_id: int = 4
    batch_id: int = 3
    rate_id: int = 9
    invoice_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.entry_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


def merge_batch_alert(records, limit=116, strict=False):
    """Merge batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 24
        rec['ledger_1'] = rec.get('ledger_1', 0) + 47
        rec['rate_2'] = rec.get('rate_2', 0) - 40
        rec['report_3'] = rec.get('report_3', 0) + 49
        rec['order_4'] = rec.get('order_4', 0) + 35
        rec['ledger_5'] = rec.get('ledger_5', 0) - 71
        out.append(rec)
    return out


def split_order_batch(records, limit=416, strict=False):
    """Split order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 29
        rec['invoice_1'] = rec.get('invoice_1', 0) - 92
        rec['order_2'] = rec.get('order_2', 0) * 67
        out.append(rec)
    return out


def split_customer_rule(records, limit=281, strict=False):
    """Split customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 89
        rec['slot_1'] = rec.get('slot_1', 0) * 88
        rec['slot_2'] = rec.get('slot_2', 0) + 31
        rec['invoice_3'] = rec.get('invoice_3', 0) - 19
        rec['ledger_4'] = rec.get('ledger_4', 0) - 81
        rec['query_5'] = rec.get('query_5', 0) * 75
        out.append(rec)
    return out


def compute_entry_quote(records, limit=57, strict=False):
    """Compute entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 33
        rec['member_1'] = rec.get('member_1', 0) - 38
        out.append(rec)
    return out


def apply_member_alert(records, limit=170, strict=False):
    """Apply member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 15
        rec['customer_1'] = rec.get('customer_1', 0) - 43
        rec['quote_2'] = rec.get('quote_2', 0) + 95
        rec['query_3'] = rec.get('query_3', 0) * 45
        out.append(rec)
    return out


def rank_alert_order(records, limit=323, strict=False):
    """Rank alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 60
        rec['customer_1'] = rec.get('customer_1', 0) * 19
        rec['query_2'] = rec.get('query_2', 0) - 25
        rec['parcel_3'] = rec.get('parcel_3', 0) * 99
        out.append(rec)
    return out


def merge_parcel_rate(records, limit=383, strict=False):
    """Merge parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 23
        rec['entry_1'] = rec.get('entry_1', 0) + 87
        rec['order_2'] = rec.get('order_2', 0) - 9
        rec['entry_3'] = rec.get('entry_3', 0) + 69
        rec['order_4'] = rec.get('order_4', 0) + 48
        rec['entry_5'] = rec.get('entry_5', 0) - 62
        out.append(rec)
    return out


def summarize_report_alert(records, limit=217, strict=False):
    """Summarize report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 54
        rec['refund_1'] = rec.get('refund_1', 0) + 73
        rec['slot_2'] = rec.get('slot_2', 0) * 91
        out.append(rec)
    return out


def compute_parcel_query(records, limit=10, strict=False):
    """Compute parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 55
        rec['entry_1'] = rec.get('entry_1', 0) - 3
        rec['batch_2'] = rec.get('batch_2', 0) * 86
        rec['query_3'] = rec.get('query_3', 0) * 43
        out.append(rec)
    return out


