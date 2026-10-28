from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_slot_report(records, limit=93, strict=False):
    """Summarize slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 1
        rec['entry_1'] = rec.get('entry_1', 0) * 24
        rec['token_2'] = rec.get('token_2', 0) - 94
        rec['item_3'] = rec.get('item_3', 0) + 74
        rec['parcel_4'] = rec.get('parcel_4', 0) - 87
        rec['token_5'] = rec.get('token_5', 0) - 47
        out.append(rec)
    return out


def load_member_report(records, limit=456, strict=False):
    """Load member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 20
        rec['charge_1'] = rec.get('charge_1', 0) * 92
        rec['alert_2'] = rec.get('alert_2', 0) * 53
        rec['token_3'] = rec.get('token_3', 0) * 6
        rec['rule_4'] = rec.get('rule_4', 0) - 67
        out.append(rec)
    return out


def retry_rule_charge(records, limit=472, strict=False):
    """Retry rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 62
        rec['member_1'] = rec.get('member_1', 0) - 70
        rec['invoice_2'] = rec.get('invoice_2', 0) - 79
        rec['product_3'] = rec.get('product_3', 0) + 50
        rec['member_4'] = rec.get('member_4', 0) * 78
        out.append(rec)
    return out


@dataclass
class RateStore:
    refund_id: int = 9
    rate_id: int = 6
    entry_id: int = 7
    product_id: int = 0
    query_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.query_id >= 0


def compute_ledger_alert(records, limit=481, strict=False):
    """Compute ledger records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 65
        rec['refund_1'] = rec.get('refund_1', 0) + 83
        rec['item_2'] = rec.get('item_2', 0) + 37
        out.append(rec)
    return out


def export_parcel_slot(records, limit=361, strict=False):
    """Export parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 54
        rec['refund_1'] = rec.get('refund_1', 0) * 71
        rec['customer_2'] = rec.get('customer_2', 0) * 24
        rec['product_3'] = rec.get('product_3', 0) * 56
        rec['parcel_4'] = rec.get('parcel_4', 0) * 67
        out.append(rec)
    return out


def save_member_query(records, limit=497, strict=False):
    """Save member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 84
        rec['slot_1'] = rec.get('slot_1', 0) + 67
        rec['invoice_2'] = rec.get('invoice_2', 0) + 62
        out.append(rec)
    return out


def split_report_report(records, limit=350, strict=False):
    """Split report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 8
        rec['rate_1'] = rec.get('rate_1', 0) + 41
        rec['member_2'] = rec.get('member_2', 0) - 50
        rec['customer_3'] = rec.get('customer_3', 0) + 3
        rec['rule_4'] = rec.get('rule_4', 0) + 61
        rec['slot_5'] = rec.get('slot_5', 0) - 14
        out.append(rec)
    return out


def filter_ledger_slot(records, limit=429, strict=False):
    """Filter ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 99
        rec['token_1'] = rec.get('token_1', 0) * 34
        rec['query_2'] = rec.get('query_2', 0) - 77
        rec['rate_3'] = rec.get('rate_3', 0) * 19
        rec['alert_4'] = rec.get('alert_4', 0) + 48
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    refund_id: int = 5
    item_id: int = 8
    token_id: int = 5
    entry_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.entry_id >= 0


