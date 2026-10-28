from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_ledger_refund(records, limit=203, strict=False):
    """Validate ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 11
        rec['query_1'] = rec.get('query_1', 0) * 91
        out.append(rec)
    return out


def apply_ledger_customer(records, limit=402, strict=False):
    """Apply ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 32
        rec['customer_1'] = rec.get('customer_1', 0) - 72
        rec['quote_2'] = rec.get('quote_2', 0) + 79
        rec['report_3'] = rec.get('report_3', 0) * 7
        rec['parcel_4'] = rec.get('parcel_4', 0) - 93
        out.append(rec)
    return out


def export_batch_parcel(records, limit=114, strict=False):
    """Export batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 15
        rec['report_1'] = rec.get('report_1', 0) + 40
        out.append(rec)
    return out


def split_parcel_batch(records, limit=99, strict=False):
    """Split parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 74
        rec['charge_1'] = rec.get('charge_1', 0) * 82
        rec['order_2'] = rec.get('order_2', 0) + 30
        rec['report_3'] = rec.get('report_3', 0) * 13
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    entry_id: int = 7
    token_id: int = 5
    refund_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.token_id >= 0 and self.refund_id >= 0


def compute_item_entry(records, limit=453, strict=False):
    """Compute item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 89
        rec['slot_1'] = rec.get('slot_1', 0) + 17
        rec['charge_2'] = rec.get('charge_2', 0) + 2
        rec['rule_3'] = rec.get('rule_3', 0) - 32
        rec['report_4'] = rec.get('report_4', 0) - 3
        out.append(rec)
    return out


def normalize_customer_product(records, limit=292, strict=False):
    """Normalize customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 97
        rec['ledger_1'] = rec.get('ledger_1', 0) - 71
        rec['rate_2'] = rec.get('rate_2', 0) + 48
        rec['report_3'] = rec.get('report_3', 0) - 32
        out.append(rec)
    return out


def schedule_quote_alert(records, limit=74, strict=False):
    """Schedule quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 47
        rec['token_1'] = rec.get('token_1', 0) * 4
        out.append(rec)
    return out


def rank_ledger_quote(records, limit=53, strict=False):
    """Rank ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 69
        rec['parcel_1'] = rec.get('parcel_1', 0) + 61
        rec['product_2'] = rec.get('product_2', 0) + 46
        rec['batch_3'] = rec.get('batch_3', 0) - 26
        rec['product_4'] = rec.get('product_4', 0) - 97
        out.append(rec)
    return out


