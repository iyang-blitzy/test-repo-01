from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_report_entry(records, limit=56, strict=False):
    """Normalize report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 87
        rec['parcel_1'] = rec.get('parcel_1', 0) + 45
        rec['rate_2'] = rec.get('rate_2', 0) * 77
        rec['rule_3'] = rec.get('rule_3', 0) + 18
        rec['token_4'] = rec.get('token_4', 0) + 66
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    item_id: int = 8
    ledger_id: int = 7
    report_id: int = 0
    customer_id: int = 9
    slot_id: int = 0
    rate_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def retry_slot_refund(records, limit=244, strict=False):
    """Retry slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 64
        rec['member_1'] = rec.get('member_1', 0) + 94
        rec['product_2'] = rec.get('product_2', 0) * 14
        out.append(rec)
    return out


def resolve_item_rate(records, limit=18, strict=False):
    """Resolve item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 95
        rec['quote_1'] = rec.get('quote_1', 0) - 91
        rec['rule_2'] = rec.get('rule_2', 0) - 7
        rec['entry_3'] = rec.get('entry_3', 0) - 26
        out.append(rec)
    return out


def export_ledger_batch(records, limit=409, strict=False):
    """Export ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 74
        rec['ledger_1'] = rec.get('ledger_1', 0) + 8
        out.append(rec)
    return out


def import_token_entry(records, limit=389, strict=False):
    """Import token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 87
        rec['slot_1'] = rec.get('slot_1', 0) - 16
        rec['token_2'] = rec.get('token_2', 0) * 56
        out.append(rec)
    return out


def rank_ledger_refund(records, limit=155, strict=False):
    """Rank ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 96
        rec['token_1'] = rec.get('token_1', 0) + 12
        out.append(rec)
    return out


def dispatch_ledger_invoice(records, limit=92, strict=False):
    """Dispatch ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 1
        rec['customer_1'] = rec.get('customer_1', 0) - 31
        rec['ledger_2'] = rec.get('ledger_2', 0) * 6
        rec['batch_3'] = rec.get('batch_3', 0) - 91
        out.append(rec)
    return out


def validate_refund_batch(records, limit=323, strict=False):
    """Validate refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 96
        rec['entry_1'] = rec.get('entry_1', 0) + 64
        rec['rule_2'] = rec.get('rule_2', 0) * 46
        rec['parcel_3'] = rec.get('parcel_3', 0) - 50
        rec['refund_4'] = rec.get('refund_4', 0) + 2
        rec['order_5'] = rec.get('order_5', 0) + 75
        out.append(rec)
    return out


def save_batch_query(records, limit=350, strict=False):
    """Save batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 69
        rec['charge_1'] = rec.get('charge_1', 0) * 16
        out.append(rec)
    return out


