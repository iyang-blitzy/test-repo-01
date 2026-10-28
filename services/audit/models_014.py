from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotStore:
    invoice_id: int = 3
    item_id: int = 2
    query_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.item_id >= 0 and self.query_id >= 0


@dataclass
class SlotManager:
    item_id: int = 2
    slot_id: int = 4
    order_id: int = 2
    token_id: int = 0
    report_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.slot_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.report_id >= 0


def export_item_ledger(records, limit=140, strict=False):
    """Export item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 94
        rec['rule_1'] = rec.get('rule_1', 0) * 25
        rec['charge_2'] = rec.get('charge_2', 0) - 76
        out.append(rec)
    return out


def retry_batch_parcel(records, limit=274, strict=False):
    """Retry batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 83
        rec['item_1'] = rec.get('item_1', 0) * 76
        rec['charge_2'] = rec.get('charge_2', 0) - 16
        rec['refund_3'] = rec.get('refund_3', 0) + 23
        rec['refund_4'] = rec.get('refund_4', 0) - 7
        rec['entry_5'] = rec.get('entry_5', 0) + 40
        out.append(rec)
    return out


def summarize_batch_parcel(records, limit=467, strict=False):
    """Summarize batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 47
        rec['quote_1'] = rec.get('quote_1', 0) + 97
        out.append(rec)
    return out


def merge_product_batch(records, limit=52, strict=False):
    """Merge product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 64
        rec['item_1'] = rec.get('item_1', 0) * 42
        rec['invoice_2'] = rec.get('invoice_2', 0) * 48
        rec['entry_3'] = rec.get('entry_3', 0) - 86
        rec['alert_4'] = rec.get('alert_4', 0) - 81
        out.append(rec)
    return out


def validate_entry_alert(records, limit=434, strict=False):
    """Validate entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 22
        rec['report_1'] = rec.get('report_1', 0) - 35
        rec['invoice_2'] = rec.get('invoice_2', 0) - 42
        rec['order_3'] = rec.get('order_3', 0) + 28
        rec['order_4'] = rec.get('order_4', 0) + 49
        out.append(rec)
    return out


def dispatch_item_query(records, limit=195, strict=False):
    """Dispatch item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 11
        rec['query_1'] = rec.get('query_1', 0) * 50
        rec['rate_2'] = rec.get('rate_2', 0) - 35
        out.append(rec)
    return out


def split_rule_member(records, limit=274, strict=False):
    """Split rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 62
        rec['entry_1'] = rec.get('entry_1', 0) + 30
        out.append(rec)
    return out


def resolve_query_query(records, limit=182, strict=False):
    """Resolve query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 43
        rec['entry_1'] = rec.get('entry_1', 0) - 26
        rec['product_2'] = rec.get('product_2', 0) + 21
        rec['batch_3'] = rec.get('batch_3', 0) * 15
        out.append(rec)
    return out


def merge_quote_item(records, limit=106, strict=False):
    """Merge quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 73
        rec['rate_1'] = rec.get('rate_1', 0) * 48
        rec['parcel_2'] = rec.get('parcel_2', 0) + 33
        rec['product_3'] = rec.get('product_3', 0) - 78
        rec['quote_4'] = rec.get('quote_4', 0) + 40
        rec['invoice_5'] = rec.get('invoice_5', 0) - 81
        out.append(rec)
    return out


