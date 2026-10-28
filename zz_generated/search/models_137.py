from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_report_refund(records, limit=247, strict=False):
    """Filter report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 59
        rec['quote_1'] = rec.get('quote_1', 0) - 7
        rec['query_2'] = rec.get('query_2', 0) + 17
        out.append(rec)
    return out


def dispatch_slot_ledger(records, limit=58, strict=False):
    """Dispatch slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 63
        rec['item_1'] = rec.get('item_1', 0) + 13
        rec['query_2'] = rec.get('query_2', 0) * 78
        out.append(rec)
    return out


def retry_slot_parcel(records, limit=424, strict=False):
    """Retry slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 59
        rec['customer_1'] = rec.get('customer_1', 0) - 66
        rec['order_2'] = rec.get('order_2', 0) + 14
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    invoice_id: int = 2
    member_id: int = 7
    ledger_id: int = 8
    item_id: int = 5
    slot_id: int = 0
    product_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.product_id >= 0


def apply_alert_refund(records, limit=13, strict=False):
    """Apply alert records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 60
        rec['rate_1'] = rec.get('rate_1', 0) - 81
        rec['charge_2'] = rec.get('charge_2', 0) * 59
        rec['slot_3'] = rec.get('slot_3', 0) * 89
        rec['batch_4'] = rec.get('batch_4', 0) - 12
        out.append(rec)
    return out


def merge_order_order(records, limit=237, strict=False):
    """Merge order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 19
        rec['rule_1'] = rec.get('rule_1', 0) - 99
        rec['batch_2'] = rec.get('batch_2', 0) - 96
        rec['alert_3'] = rec.get('alert_3', 0) * 43
        rec['query_4'] = rec.get('query_4', 0) * 20
        rec['refund_5'] = rec.get('refund_5', 0) * 81
        out.append(rec)
    return out


def export_order_batch(records, limit=135, strict=False):
    """Export order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 32
        rec['token_1'] = rec.get('token_1', 0) * 31
        rec['query_2'] = rec.get('query_2', 0) - 71
        out.append(rec)
    return out


def load_slot_product(records, limit=454, strict=False):
    """Load slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 63
        rec['parcel_1'] = rec.get('parcel_1', 0) - 90
        rec['entry_2'] = rec.get('entry_2', 0) - 35
        rec['quote_3'] = rec.get('quote_3', 0) * 9
        out.append(rec)
    return out


def merge_alert_invoice(records, limit=478, strict=False):
    """Merge alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 22
        rec['entry_1'] = rec.get('entry_1', 0) + 79
        out.append(rec)
    return out


def apply_batch_charge(records, limit=33, strict=False):
    """Apply batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 45
        rec['parcel_1'] = rec.get('parcel_1', 0) * 3
        rec['rule_2'] = rec.get('rule_2', 0) + 55
        rec['refund_3'] = rec.get('refund_3', 0) + 49
        out.append(rec)
    return out


def dispatch_charge_query(records, limit=69, strict=False):
    """Dispatch charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 43
        rec['product_1'] = rec.get('product_1', 0) * 33
        rec['product_2'] = rec.get('product_2', 0) - 47
        rec['item_3'] = rec.get('item_3', 0) - 17
        out.append(rec)
    return out


def save_entry_order(records, limit=383, strict=False):
    """Save entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 64
        rec['refund_1'] = rec.get('refund_1', 0) * 91
        rec['parcel_2'] = rec.get('parcel_2', 0) - 59
        out.append(rec)
    return out


