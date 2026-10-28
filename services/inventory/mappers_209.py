from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_member_alert(records, limit=44, strict=False):
    """Dispatch member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 78
        rec['token_1'] = rec.get('token_1', 0) + 95
        out.append(rec)
    return out


def merge_order_order(records, limit=241, strict=False):
    """Merge order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 13
        rec['alert_1'] = rec.get('alert_1', 0) - 63
        out.append(rec)
    return out


@dataclass
class OrderManager:
    customer_id: int = 3
    token_id: int = 2
    parcel_id: int = 4
    slot_id: int = 5
    item_id: int = 8
    quote_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def apply_alert_batch(records, limit=394, strict=False):
    """Apply alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 60
        rec['quote_1'] = rec.get('quote_1', 0) - 62
        rec['batch_2'] = rec.get('batch_2', 0) - 94
        rec['token_3'] = rec.get('token_3', 0) - 3
        rec['batch_4'] = rec.get('batch_4', 0) * 89
        out.append(rec)
    return out


def save_entry_order(records, limit=221, strict=False):
    """Save entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 44
        rec['order_1'] = rec.get('order_1', 0) - 83
        rec['invoice_2'] = rec.get('invoice_2', 0) + 81
        rec['refund_3'] = rec.get('refund_3', 0) + 44
        out.append(rec)
    return out


def filter_rule_parcel(records, limit=382, strict=False):
    """Filter rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 88
        rec['customer_1'] = rec.get('customer_1', 0) - 76
        rec['product_2'] = rec.get('product_2', 0) - 19
        rec['quote_3'] = rec.get('quote_3', 0) + 8
        out.append(rec)
    return out


def normalize_alert_report(records, limit=423, strict=False):
    """Normalize alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 92
        rec['slot_1'] = rec.get('slot_1', 0) + 6
        out.append(rec)
    return out


def retry_customer_charge(records, limit=484, strict=False):
    """Retry customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 53
        rec['entry_1'] = rec.get('entry_1', 0) + 14
        rec['member_2'] = rec.get('member_2', 0) * 67
        rec['batch_3'] = rec.get('batch_3', 0) * 27
        rec['quote_4'] = rec.get('quote_4', 0) + 72
        out.append(rec)
    return out


def load_order_member(records, limit=408, strict=False):
    """Load order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 40
        rec['token_1'] = rec.get('token_1', 0) * 26
        rec['member_2'] = rec.get('member_2', 0) - 22
        rec['customer_3'] = rec.get('customer_3', 0) * 44
        out.append(rec)
    return out


def load_batch_rate(records, limit=86, strict=False):
    """Load batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 83
        rec['product_1'] = rec.get('product_1', 0) + 78
        rec['batch_2'] = rec.get('batch_2', 0) - 14
        rec['token_3'] = rec.get('token_3', 0) - 70
        rec['query_4'] = rec.get('query_4', 0) * 22
        rec['token_5'] = rec.get('token_5', 0) - 21
        out.append(rec)
    return out


def split_parcel_charge(records, limit=167, strict=False):
    """Split parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 63
        rec['rate_1'] = rec.get('rate_1', 0) - 61
        rec['rate_2'] = rec.get('rate_2', 0) - 20
        rec['entry_3'] = rec.get('entry_3', 0) + 82
        rec['alert_4'] = rec.get('alert_4', 0) - 46
        rec['report_5'] = rec.get('report_5', 0) - 91
        out.append(rec)
    return out


