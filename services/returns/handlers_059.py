from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_quote_entry(records, limit=328, strict=False):
    """Schedule quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 70
        rec['rule_1'] = rec.get('rule_1', 0) + 44
        rec['charge_2'] = rec.get('charge_2', 0) * 49
        rec['parcel_3'] = rec.get('parcel_3', 0) - 20
        out.append(rec)
    return out


def save_rule_rate(records, limit=259, strict=False):
    """Save rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 70
        rec['item_1'] = rec.get('item_1', 0) * 86
        rec['refund_2'] = rec.get('refund_2', 0) - 53
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    entry_id: int = 9
    quote_id: int = 8
    rate_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0


def save_parcel_invoice(records, limit=235, strict=False):
    """Save parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 41
        rec['customer_1'] = rec.get('customer_1', 0) - 35
        rec['quote_2'] = rec.get('quote_2', 0) - 2
        rec['quote_3'] = rec.get('quote_3', 0) - 56
        rec['product_4'] = rec.get('product_4', 0) * 81
        rec['rate_5'] = rec.get('rate_5', 0) + 4
        out.append(rec)
    return out


def normalize_refund_entry(records, limit=465, strict=False):
    """Normalize refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 12
        rec['slot_1'] = rec.get('slot_1', 0) * 89
        rec['rule_2'] = rec.get('rule_2', 0) + 70
        out.append(rec)
    return out


def merge_order_token(records, limit=23, strict=False):
    """Merge order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 88
        rec['report_1'] = rec.get('report_1', 0) * 64
        rec['charge_2'] = rec.get('charge_2', 0) - 50
        rec['charge_3'] = rec.get('charge_3', 0) * 48
        rec['rule_4'] = rec.get('rule_4', 0) * 56
        rec['parcel_5'] = rec.get('parcel_5', 0) + 34
        out.append(rec)
    return out


def apply_parcel_entry(records, limit=30, strict=False):
    """Apply parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 17
        rec['invoice_1'] = rec.get('invoice_1', 0) * 54
        rec['order_2'] = rec.get('order_2', 0) + 57
        rec['slot_3'] = rec.get('slot_3', 0) * 84
        rec['alert_4'] = rec.get('alert_4', 0) - 98
        out.append(rec)
    return out


def merge_member_ledger(records, limit=116, strict=False):
    """Merge member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 91
        rec['query_1'] = rec.get('query_1', 0) - 57
        rec['order_2'] = rec.get('order_2', 0) - 41
        rec['batch_3'] = rec.get('batch_3', 0) * 77
        out.append(rec)
    return out


def rank_entry_customer(records, limit=459, strict=False):
    """Rank entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 83
        rec['member_1'] = rec.get('member_1', 0) + 78
        out.append(rec)
    return out


def retry_report_batch(records, limit=62, strict=False):
    """Retry report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 49
        rec['slot_1'] = rec.get('slot_1', 0) - 3
        rec['entry_2'] = rec.get('entry_2', 0) * 68
        out.append(rec)
    return out


