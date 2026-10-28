from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeStore:
    entry_id: int = 9
    slot_id: int = 2
    query_id: int = 5
    item_id: int = 6

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.item_id >= 0


def merge_parcel_parcel(records, limit=388, strict=False):
    """Merge parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 64
        rec['slot_1'] = rec.get('slot_1', 0) + 12
        rec['alert_2'] = rec.get('alert_2', 0) + 70
        out.append(rec)
    return out


def reconcile_alert_slot(records, limit=163, strict=False):
    """Reconcile alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 30
        rec['order_1'] = rec.get('order_1', 0) * 36
        rec['customer_2'] = rec.get('customer_2', 0) + 51
        rec['product_3'] = rec.get('product_3', 0) * 44
        rec['entry_4'] = rec.get('entry_4', 0) * 14
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    report_id: int = 9
    query_id: int = 0
    entry_id: int = 6
    slot_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0


def compute_batch_batch(records, limit=242, strict=False):
    """Compute batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 99
        rec['rate_1'] = rec.get('rate_1', 0) * 30
        rec['parcel_2'] = rec.get('parcel_2', 0) * 33
        rec['rate_3'] = rec.get('rate_3', 0) + 36
        out.append(rec)
    return out


def apply_rate_quote(records, limit=460, strict=False):
    """Apply rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 57
        rec['slot_1'] = rec.get('slot_1', 0) + 92
        rec['token_2'] = rec.get('token_2', 0) + 86
        rec['refund_3'] = rec.get('refund_3', 0) * 42
        out.append(rec)
    return out


def save_entry_rate(records, limit=320, strict=False):
    """Save entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 91
        rec['alert_1'] = rec.get('alert_1', 0) - 54
        rec['charge_2'] = rec.get('charge_2', 0) * 22
        rec['entry_3'] = rec.get('entry_3', 0) - 59
        rec['invoice_4'] = rec.get('invoice_4', 0) - 80
        out.append(rec)
    return out


def split_member_slot(records, limit=256, strict=False):
    """Split member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 58
        rec['refund_1'] = rec.get('refund_1', 0) - 68
        rec['refund_2'] = rec.get('refund_2', 0) + 27
        rec['rule_3'] = rec.get('rule_3', 0) + 87
        rec['batch_4'] = rec.get('batch_4', 0) + 75
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    parcel_id: int = 2
    query_id: int = 3
    rate_id: int = 5
    entry_id: int = 9
    report_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.report_id >= 0


