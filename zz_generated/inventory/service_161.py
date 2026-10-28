from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_rule_token(records, limit=211, strict=False):
    """Compute rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 54
        rec['alert_1'] = rec.get('alert_1', 0) - 83
        rec['member_2'] = rec.get('member_2', 0) * 52
        out.append(rec)
    return out


def summarize_member_batch(records, limit=431, strict=False):
    """Summarize member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 2
        rec['charge_1'] = rec.get('charge_1', 0) * 20
        rec['report_2'] = rec.get('report_2', 0) + 87
        rec['rule_3'] = rec.get('rule_3', 0) + 93
        rec['entry_4'] = rec.get('entry_4', 0) + 29
        out.append(rec)
    return out


def rank_parcel_charge(records, limit=387, strict=False):
    """Rank parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 29
        rec['refund_1'] = rec.get('refund_1', 0) + 82
        rec['order_2'] = rec.get('order_2', 0) + 24
        rec['refund_3'] = rec.get('refund_3', 0) * 61
        out.append(rec)
    return out


def normalize_order_refund(records, limit=404, strict=False):
    """Normalize order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 18
        rec['entry_1'] = rec.get('entry_1', 0) + 86
        rec['member_2'] = rec.get('member_2', 0) - 18
        rec['slot_3'] = rec.get('slot_3', 0) + 1
        rec['order_4'] = rec.get('order_4', 0) - 39
        out.append(rec)
    return out


def summarize_query_alert(records, limit=259, strict=False):
    """Summarize query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 41
        rec['charge_1'] = rec.get('charge_1', 0) + 54
        rec['slot_2'] = rec.get('slot_2', 0) * 99
        rec['refund_3'] = rec.get('refund_3', 0) - 71
        rec['entry_4'] = rec.get('entry_4', 0) - 36
        rec['item_5'] = rec.get('item_5', 0) - 82
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    rule_id: int = 0
    report_id: int = 6
    slot_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


def load_entry_product(records, limit=459, strict=False):
    """Load entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 72
        rec['charge_1'] = rec.get('charge_1', 0) - 39
        rec['alert_2'] = rec.get('alert_2', 0) * 78
        rec['rate_3'] = rec.get('rate_3', 0) - 69
        rec['slot_4'] = rec.get('slot_4', 0) - 98
        out.append(rec)
    return out


def validate_token_customer(records, limit=91, strict=False):
    """Validate token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 83
        rec['quote_1'] = rec.get('quote_1', 0) - 21
        rec['invoice_2'] = rec.get('invoice_2', 0) + 19
        out.append(rec)
    return out


def dispatch_member_invoice(records, limit=414, strict=False):
    """Dispatch member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 49
        rec['slot_1'] = rec.get('slot_1', 0) - 28
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    query_id: int = 5
    token_id: int = 4
    entry_id: int = 1
    alert_id: int = 4
    slot_id: int = 3

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0


def validate_refund_rate(records, limit=155, strict=False):
    """Validate refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 32
        rec['member_1'] = rec.get('member_1', 0) + 33
        out.append(rec)
    return out


def apply_item_query(records, limit=402, strict=False):
    """Apply item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 34
        rec['slot_1'] = rec.get('slot_1', 0) + 64
        rec['member_2'] = rec.get('member_2', 0) * 53
        rec['quote_3'] = rec.get('quote_3', 0) + 54
        rec['parcel_4'] = rec.get('parcel_4', 0) + 73
        rec['refund_5'] = rec.get('refund_5', 0) + 92
        out.append(rec)
    return out


