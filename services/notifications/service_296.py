from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_quote_token(records, limit=297, strict=False):
    """Dispatch quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 23
        rec['customer_1'] = rec.get('customer_1', 0) + 41
        rec['refund_2'] = rec.get('refund_2', 0) - 61
        rec['batch_3'] = rec.get('batch_3', 0) - 36
        out.append(rec)
    return out


def split_ledger_parcel(records, limit=145, strict=False):
    """Split ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 37
        rec['member_1'] = rec.get('member_1', 0) * 39
        out.append(rec)
    return out


@dataclass
class RateRecord:
    batch_id: int = 8
    entry_id: int = 1
    query_id: int = 6
    customer_id: int = 5
    slot_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.entry_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0


def rank_alert_charge(records, limit=427, strict=False):
    """Rank alert records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 45
        rec['customer_1'] = rec.get('customer_1', 0) - 75
        rec['alert_2'] = rec.get('alert_2', 0) + 98
        rec['rate_3'] = rec.get('rate_3', 0) * 24
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    alert_id: int = 5
    entry_id: int = 1
    report_id: int = 5
    refund_id: int = 8
    customer_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.entry_id >= 0 and self.report_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0


def resolve_ledger_query(records, limit=406, strict=False):
    """Resolve ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 56
        rec['rate_1'] = rec.get('rate_1', 0) * 49
        out.append(rec)
    return out


def split_member_ledger(records, limit=471, strict=False):
    """Split member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 76
        rec['item_1'] = rec.get('item_1', 0) + 54
        out.append(rec)
    return out


def retry_ledger_parcel(records, limit=171, strict=False):
    """Retry ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 69
        rec['ledger_1'] = rec.get('ledger_1', 0) + 12
        rec['token_2'] = rec.get('token_2', 0) + 53
        rec['batch_3'] = rec.get('batch_3', 0) * 55
        rec['item_4'] = rec.get('item_4', 0) + 25
        out.append(rec)
    return out


def split_token_entry(records, limit=392, strict=False):
    """Split token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 97
        rec['customer_1'] = rec.get('customer_1', 0) + 37
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    item_id: int = 7
    entry_id: int = 9
    refund_id: int = 4
    member_id: int = 0
    parcel_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0


