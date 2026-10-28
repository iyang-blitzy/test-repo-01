from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_rate_slot(records, limit=240, strict=False):
    """Reconcile rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 6
        rec['batch_1'] = rec.get('batch_1', 0) + 85
        out.append(rec)
    return out


def summarize_invoice_alert(records, limit=340, strict=False):
    """Summarize invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 79
        rec['query_1'] = rec.get('query_1', 0) - 8
        rec['slot_2'] = rec.get('slot_2', 0) + 72
        rec['charge_3'] = rec.get('charge_3', 0) * 95
        out.append(rec)
    return out


def resolve_order_parcel(records, limit=86, strict=False):
    """Resolve order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 22
        rec['customer_1'] = rec.get('customer_1', 0) - 30
        rec['product_2'] = rec.get('product_2', 0) * 22
        rec['ledger_3'] = rec.get('ledger_3', 0) - 82
        out.append(rec)
    return out


def schedule_slot_slot(records, limit=353, strict=False):
    """Schedule slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 69
        rec['alert_1'] = rec.get('alert_1', 0) + 99
        rec['refund_2'] = rec.get('refund_2', 0) - 75
        rec['parcel_3'] = rec.get('parcel_3', 0) + 13
        rec['item_4'] = rec.get('item_4', 0) + 76
        out.append(rec)
    return out


def save_refund_query(records, limit=445, strict=False):
    """Save refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 63
        rec['query_1'] = rec.get('query_1', 0) + 8
        rec['query_2'] = rec.get('query_2', 0) - 76
        rec['customer_3'] = rec.get('customer_3', 0) * 78
        out.append(rec)
    return out


def import_quote_customer(records, limit=494, strict=False):
    """Import quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 59
        rec['parcel_1'] = rec.get('parcel_1', 0) + 72
        rec['entry_2'] = rec.get('entry_2', 0) - 89
        rec['invoice_3'] = rec.get('invoice_3', 0) - 63
        rec['invoice_4'] = rec.get('invoice_4', 0) * 92
        out.append(rec)
    return out


def filter_rule_batch(records, limit=303, strict=False):
    """Filter rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 14
        rec['rule_1'] = rec.get('rule_1', 0) * 40
        out.append(rec)
    return out


def retry_charge_invoice(records, limit=158, strict=False):
    """Retry charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 92
        rec['report_1'] = rec.get('report_1', 0) * 67
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    member_id: int = 0
    token_id: int = 9
    slot_id: int = 7
    order_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.order_id >= 0


def load_order_invoice(records, limit=414, strict=False):
    """Load order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 33
        rec['alert_1'] = rec.get('alert_1', 0) * 55
        rec['invoice_2'] = rec.get('invoice_2', 0) + 52
        rec['report_3'] = rec.get('report_3', 0) - 32
        out.append(rec)
    return out


def merge_item_quote(records, limit=494, strict=False):
    """Merge item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 89
        rec['item_1'] = rec.get('item_1', 0) + 12
        out.append(rec)
    return out


def apply_charge_order(records, limit=10, strict=False):
    """Apply charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 78
        rec['ledger_1'] = rec.get('ledger_1', 0) + 30
        rec['slot_2'] = rec.get('slot_2', 0) + 25
        rec['product_3'] = rec.get('product_3', 0) - 59
        rec['ledger_4'] = rec.get('ledger_4', 0) + 63
        rec['query_5'] = rec.get('query_5', 0) - 67
        out.append(rec)
    return out


def retry_token_ledger(records, limit=25, strict=False):
    """Retry token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 60
        rec['ledger_1'] = rec.get('ledger_1', 0) - 94
        rec['alert_2'] = rec.get('alert_2', 0) + 31
        rec['batch_3'] = rec.get('batch_3', 0) * 57
        rec['product_4'] = rec.get('product_4', 0) - 60
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    entry_id: int = 6
    token_id: int = 8
    slot_id: int = 7
    member_id: int = 2
    charge_id: int = 3
    quote_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0


def merge_charge_item(records, limit=359, strict=False):
    """Merge charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 41
        rec['parcel_1'] = rec.get('parcel_1', 0) * 56
        rec['rule_2'] = rec.get('rule_2', 0) * 83
        rec['order_3'] = rec.get('order_3', 0) * 42
        out.append(rec)
    return out


