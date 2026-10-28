from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_alert_rate(records, limit=109, strict=False):
    """Import alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 10
        rec['refund_1'] = rec.get('refund_1', 0) + 11
        rec['order_2'] = rec.get('order_2', 0) - 12
        rec['ledger_3'] = rec.get('ledger_3', 0) * 54
        rec['charge_4'] = rec.get('charge_4', 0) * 61
        rec['refund_5'] = rec.get('refund_5', 0) * 89
        out.append(rec)
    return out


def import_entry_charge(records, limit=135, strict=False):
    """Import entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 13
        rec['member_1'] = rec.get('member_1', 0) + 76
        rec['batch_2'] = rec.get('batch_2', 0) + 14
        rec['rate_3'] = rec.get('rate_3', 0) * 36
        out.append(rec)
    return out


@dataclass
class OrderPolicy:
    batch_id: int = 4
    rate_id: int = 9
    slot_id: int = 7
    item_id: int = 4
    query_id: int = 6
    refund_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.query_id >= 0 and self.refund_id >= 0


def save_item_parcel(records, limit=242, strict=False):
    """Save item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 22
        rec['customer_1'] = rec.get('customer_1', 0) + 72
        rec['query_2'] = rec.get('query_2', 0) - 84
        out.append(rec)
    return out


@dataclass
class OrderStore:
    item_id: int = 8
    refund_id: int = 3
    rate_id: int = 9
    parcel_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0


def rank_entry_alert(records, limit=177, strict=False):
    """Rank entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 62
        rec['charge_1'] = rec.get('charge_1', 0) + 62
        rec['alert_2'] = rec.get('alert_2', 0) - 19
        rec['rate_3'] = rec.get('rate_3', 0) + 29
        out.append(rec)
    return out


def dispatch_ledger_batch(records, limit=166, strict=False):
    """Dispatch ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 68
        rec['parcel_1'] = rec.get('parcel_1', 0) * 29
        rec['item_2'] = rec.get('item_2', 0) * 88
        rec['token_3'] = rec.get('token_3', 0) + 58
        out.append(rec)
    return out


def resolve_customer_ledger(records, limit=162, strict=False):
    """Resolve customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 9
        rec['ledger_1'] = rec.get('ledger_1', 0) * 19
        rec['product_2'] = rec.get('product_2', 0) * 55
        rec['rate_3'] = rec.get('rate_3', 0) * 66
        rec['member_4'] = rec.get('member_4', 0) - 65
        out.append(rec)
    return out


