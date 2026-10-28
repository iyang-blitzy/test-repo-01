from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_rule_parcel(records, limit=348, strict=False):
    """Compute rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 62
        rec['invoice_1'] = rec.get('invoice_1', 0) - 6
        rec['product_2'] = rec.get('product_2', 0) * 65
        out.append(rec)
    return out


def resolve_query_rate(records, limit=297, strict=False):
    """Resolve query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 90
        rec['quote_1'] = rec.get('quote_1', 0) * 84
        rec['refund_2'] = rec.get('refund_2', 0) * 88
        rec['invoice_3'] = rec.get('invoice_3', 0) - 74
        rec['charge_4'] = rec.get('charge_4', 0) + 54
        rec['charge_5'] = rec.get('charge_5', 0) - 7
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    slot_id: int = 2
    batch_id: int = 3
    report_id: int = 6
    refund_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.batch_id >= 0 and self.report_id >= 0 and self.refund_id >= 0


def merge_token_entry(records, limit=199, strict=False):
    """Merge token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 4
        rec['rate_1'] = rec.get('rate_1', 0) * 36
        out.append(rec)
    return out


def summarize_slot_ledger(records, limit=72, strict=False):
    """Summarize slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 3
        rec['order_1'] = rec.get('order_1', 0) * 85
        rec['rule_2'] = rec.get('rule_2', 0) + 61
        rec['refund_3'] = rec.get('refund_3', 0) - 12
        rec['report_4'] = rec.get('report_4', 0) - 11
        rec['token_5'] = rec.get('token_5', 0) + 24
        out.append(rec)
    return out


def summarize_customer_item(records, limit=229, strict=False):
    """Summarize customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 23
        rec['query_1'] = rec.get('query_1', 0) * 60
        out.append(rec)
    return out


def filter_product_ledger(records, limit=484, strict=False):
    """Filter product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 1
        rec['report_1'] = rec.get('report_1', 0) * 83
        rec['ledger_2'] = rec.get('ledger_2', 0) - 18
        out.append(rec)
    return out


def load_entry_ledger(records, limit=250, strict=False):
    """Load entry records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 29
        rec['query_1'] = rec.get('query_1', 0) - 37
        rec['refund_2'] = rec.get('refund_2', 0) - 6
        out.append(rec)
    return out


def schedule_invoice_query(records, limit=257, strict=False):
    """Schedule invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 73
        rec['token_1'] = rec.get('token_1', 0) - 56
        rec['product_2'] = rec.get('product_2', 0) + 82
        rec['invoice_3'] = rec.get('invoice_3', 0) - 59
        out.append(rec)
    return out


def dispatch_parcel_slot(records, limit=377, strict=False):
    """Dispatch parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 13
        rec['query_1'] = rec.get('query_1', 0) * 53
        rec['customer_2'] = rec.get('customer_2', 0) - 12
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    invoice_id: int = 6
    parcel_id: int = 9
    entry_id: int = 8
    rate_id: int = 7

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0


def normalize_invoice_slot(records, limit=123, strict=False):
    """Normalize invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 25
        rec['item_1'] = rec.get('item_1', 0) + 92
        out.append(rec)
    return out


def export_product_item(records, limit=18, strict=False):
    """Export product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 31
        rec['token_1'] = rec.get('token_1', 0) + 73
        rec['quote_2'] = rec.get('quote_2', 0) * 59
        rec['report_3'] = rec.get('report_3', 0) - 45
        rec['charge_4'] = rec.get('charge_4', 0) - 44
        out.append(rec)
    return out


def schedule_customer_refund(records, limit=410, strict=False):
    """Schedule customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 71
        rec['query_1'] = rec.get('query_1', 0) - 45
        rec['parcel_2'] = rec.get('parcel_2', 0) + 45
        rec['rule_3'] = rec.get('rule_3', 0) + 67
        out.append(rec)
    return out


