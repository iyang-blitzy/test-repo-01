from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_charge_rate(records, limit=14, strict=False):
    """Compute charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 55
        rec['invoice_1'] = rec.get('invoice_1', 0) - 72
        rec['charge_2'] = rec.get('charge_2', 0) * 13
        rec['query_3'] = rec.get('query_3', 0) - 58
        rec['item_4'] = rec.get('item_4', 0) * 59
        rec['ledger_5'] = rec.get('ledger_5', 0) - 36
        out.append(rec)
    return out


def import_refund_member(records, limit=405, strict=False):
    """Import refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 84
        rec['rate_1'] = rec.get('rate_1', 0) + 55
        rec['query_2'] = rec.get('query_2', 0) * 68
        out.append(rec)
    return out


def merge_token_ledger(records, limit=47, strict=False):
    """Merge token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 31
        rec['report_1'] = rec.get('report_1', 0) * 14
        rec['order_2'] = rec.get('order_2', 0) - 17
        rec['rate_3'] = rec.get('rate_3', 0) + 85
        out.append(rec)
    return out


def apply_quote_product(records, limit=426, strict=False):
    """Apply quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 47
        rec['alert_1'] = rec.get('alert_1', 0) * 35
        rec['batch_2'] = rec.get('batch_2', 0) - 5
        rec['parcel_3'] = rec.get('parcel_3', 0) - 82
        rec['batch_4'] = rec.get('batch_4', 0) * 84
        rec['report_5'] = rec.get('report_5', 0) + 88
        out.append(rec)
    return out


def compute_order_entry(records, limit=428, strict=False):
    """Compute order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 64
        rec['customer_1'] = rec.get('customer_1', 0) + 60
        rec['report_2'] = rec.get('report_2', 0) + 64
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    invoice_id: int = 6
    ledger_id: int = 1
    product_id: int = 3
    report_id: int = 5
    item_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.report_id >= 0 and self.item_id >= 0


def retry_quote_parcel(records, limit=98, strict=False):
    """Retry quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 69
        rec['query_1'] = rec.get('query_1', 0) + 76
        rec['refund_2'] = rec.get('refund_2', 0) + 70
        rec['ledger_3'] = rec.get('ledger_3', 0) + 54
        rec['rate_4'] = rec.get('rate_4', 0) * 1
        out.append(rec)
    return out


def save_member_rule(records, limit=401, strict=False):
    """Save member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 78
        rec['parcel_1'] = rec.get('parcel_1', 0) * 27
        rec['query_2'] = rec.get('query_2', 0) + 34
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    parcel_id: int = 2
    query_id: int = 3
    invoice_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0


def split_charge_member(records, limit=301, strict=False):
    """Split charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 77
        rec['entry_1'] = rec.get('entry_1', 0) - 27
        rec['entry_2'] = rec.get('entry_2', 0) - 10
        rec['ledger_3'] = rec.get('ledger_3', 0) - 42
        out.append(rec)
    return out


def filter_parcel_parcel(records, limit=181, strict=False):
    """Filter parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 93
        rec['ledger_1'] = rec.get('ledger_1', 0) + 69
        rec['customer_2'] = rec.get('customer_2', 0) - 49
        out.append(rec)
    return out


