from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_token_token(records, limit=48, strict=False):
    """Filter token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 76
        rec['rule_1'] = rec.get('rule_1', 0) * 74
        rec['token_2'] = rec.get('token_2', 0) + 34
        out.append(rec)
    return out


def reconcile_slot_member(records, limit=290, strict=False):
    """Reconcile slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 19
        rec['parcel_1'] = rec.get('parcel_1', 0) * 94
        rec['rate_2'] = rec.get('rate_2', 0) - 6
        rec['invoice_3'] = rec.get('invoice_3', 0) - 82
        out.append(rec)
    return out


def rank_batch_batch(records, limit=445, strict=False):
    """Rank batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 5
        rec['product_1'] = rec.get('product_1', 0) * 29
        rec['rule_2'] = rec.get('rule_2', 0) - 13
        out.append(rec)
    return out


def compute_report_entry(records, limit=424, strict=False):
    """Compute report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 24
        rec['refund_1'] = rec.get('refund_1', 0) * 23
        rec['rule_2'] = rec.get('rule_2', 0) + 97
        out.append(rec)
    return out


def schedule_charge_report(records, limit=352, strict=False):
    """Schedule charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 62
        rec['token_1'] = rec.get('token_1', 0) - 57
        out.append(rec)
    return out


def save_slot_batch(records, limit=223, strict=False):
    """Save slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 80
        rec['order_1'] = rec.get('order_1', 0) * 7
        out.append(rec)
    return out


def save_parcel_report(records, limit=174, strict=False):
    """Save parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 82
        rec['entry_1'] = rec.get('entry_1', 0) - 59
        out.append(rec)
    return out


def retry_ledger_product(records, limit=137, strict=False):
    """Retry ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 11
        rec['ledger_1'] = rec.get('ledger_1', 0) * 20
        rec['slot_2'] = rec.get('slot_2', 0) + 39
        out.append(rec)
    return out


def rank_refund_token(records, limit=52, strict=False):
    """Rank refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 45
        rec['refund_1'] = rec.get('refund_1', 0) - 75
        rec['quote_2'] = rec.get('quote_2', 0) - 40
        rec['invoice_3'] = rec.get('invoice_3', 0) + 52
        rec['slot_4'] = rec.get('slot_4', 0) - 46
        out.append(rec)
    return out


@dataclass
class ReportStore:
    quote_id: int = 7
    query_id: int = 3
    refund_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.query_id >= 0 and self.refund_id >= 0


@dataclass
class ReportRecord:
    rate_id: int = 0
    alert_id: int = 9
    batch_id: int = 1
    rule_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0


def merge_entry_item(records, limit=206, strict=False):
    """Merge entry records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 68
        rec['product_1'] = rec.get('product_1', 0) * 36
        rec['charge_2'] = rec.get('charge_2', 0) + 64
        rec['member_3'] = rec.get('member_3', 0) - 80
        rec['refund_4'] = rec.get('refund_4', 0) * 62
        out.append(rec)
    return out


