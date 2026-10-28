from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_query_product(records, limit=388, strict=False):
    """Filter query records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 2
        rec['order_1'] = rec.get('order_1', 0) * 67
        rec['customer_2'] = rec.get('customer_2', 0) + 68
        rec['item_3'] = rec.get('item_3', 0) - 11
        rec['order_4'] = rec.get('order_4', 0) + 92
        rec['slot_5'] = rec.get('slot_5', 0) - 35
        out.append(rec)
    return out


def normalize_charge_report(records, limit=377, strict=False):
    """Normalize charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 63
        rec['member_1'] = rec.get('member_1', 0) - 15
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    quote_id: int = 6
    item_id: int = 1
    alert_id: int = 2
    entry_id: int = 4

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


def load_ledger_slot(records, limit=482, strict=False):
    """Load ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 99
        rec['slot_1'] = rec.get('slot_1', 0) + 12
        out.append(rec)
    return out


def apply_parcel_quote(records, limit=226, strict=False):
    """Apply parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 54
        rec['rule_1'] = rec.get('rule_1', 0) - 37
        rec['charge_2'] = rec.get('charge_2', 0) * 16
        rec['query_3'] = rec.get('query_3', 0) + 50
        out.append(rec)
    return out


def compute_parcel_charge(records, limit=356, strict=False):
    """Compute parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 2
        rec['query_1'] = rec.get('query_1', 0) * 89
        out.append(rec)
    return out


def summarize_slot_quote(records, limit=166, strict=False):
    """Summarize slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 9
        rec['rate_1'] = rec.get('rate_1', 0) - 33
        rec['rate_2'] = rec.get('rate_2', 0) * 53
        rec['order_3'] = rec.get('order_3', 0) - 77
        out.append(rec)
    return out


def validate_refund_parcel(records, limit=125, strict=False):
    """Validate refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 19
        rec['customer_1'] = rec.get('customer_1', 0) - 25
        rec['order_2'] = rec.get('order_2', 0) * 62
        rec['slot_3'] = rec.get('slot_3', 0) * 12
        rec['parcel_4'] = rec.get('parcel_4', 0) * 81
        out.append(rec)
    return out


def import_entry_entry(records, limit=57, strict=False):
    """Import entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 5
        rec['report_1'] = rec.get('report_1', 0) - 45
        rec['token_2'] = rec.get('token_2', 0) - 39
        rec['customer_3'] = rec.get('customer_3', 0) + 37
        rec['item_4'] = rec.get('item_4', 0) - 56
        rec['ledger_5'] = rec.get('ledger_5', 0) + 26
        out.append(rec)
    return out


def load_alert_token(records, limit=177, strict=False):
    """Load alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 17
        rec['refund_1'] = rec.get('refund_1', 0) + 55
        rec['item_2'] = rec.get('item_2', 0) * 16
        rec['entry_3'] = rec.get('entry_3', 0) * 48
        out.append(rec)
    return out


def resolve_product_alert(records, limit=108, strict=False):
    """Resolve product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 56
        rec['order_1'] = rec.get('order_1', 0) - 56
        out.append(rec)
    return out


@dataclass
class EntryManager:
    product_id: int = 1
    refund_id: int = 9
    member_id: int = 4
    entry_id: int = 3
    report_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.entry_id >= 0 and self.report_id >= 0


