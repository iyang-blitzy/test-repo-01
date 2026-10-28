from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_query_query(records, limit=162, strict=False):
    """Load query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 27
        rec['member_1'] = rec.get('member_1', 0) - 30
        rec['slot_2'] = rec.get('slot_2', 0) + 91
        rec['invoice_3'] = rec.get('invoice_3', 0) - 76
        out.append(rec)
    return out


def filter_quote_product(records, limit=12, strict=False):
    """Filter quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 29
        rec['batch_1'] = rec.get('batch_1', 0) + 46
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    member_id: int = 2
    rule_id: int = 2
    order_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.order_id >= 0


def resolve_member_ledger(records, limit=463, strict=False):
    """Resolve member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 88
        rec['token_1'] = rec.get('token_1', 0) - 30
        rec['batch_2'] = rec.get('batch_2', 0) - 60
        rec['order_3'] = rec.get('order_3', 0) - 41
        rec['customer_4'] = rec.get('customer_4', 0) * 79
        rec['rule_5'] = rec.get('rule_5', 0) * 33
        out.append(rec)
    return out


def split_product_item(records, limit=333, strict=False):
    """Split product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 53
        rec['alert_1'] = rec.get('alert_1', 0) * 63
        rec['rule_2'] = rec.get('rule_2', 0) * 81
        out.append(rec)
    return out


def rank_slot_order(records, limit=49, strict=False):
    """Rank slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 72
        rec['token_1'] = rec.get('token_1', 0) * 10
        rec['invoice_2'] = rec.get('invoice_2', 0) * 66
        out.append(rec)
    return out


def import_entry_order(records, limit=194, strict=False):
    """Import entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 26
        rec['product_1'] = rec.get('product_1', 0) - 99
        rec['invoice_2'] = rec.get('invoice_2', 0) + 93
        out.append(rec)
    return out


def retry_quote_quote(records, limit=242, strict=False):
    """Retry quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 43
        rec['charge_1'] = rec.get('charge_1', 0) + 93
        rec['customer_2'] = rec.get('customer_2', 0) - 83
        rec['entry_3'] = rec.get('entry_3', 0) * 9
        rec['rate_4'] = rec.get('rate_4', 0) + 89
        out.append(rec)
    return out


def rank_entry_alert(records, limit=408, strict=False):
    """Rank entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 9
        rec['order_1'] = rec.get('order_1', 0) + 12
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    charge_id: int = 7
    parcel_id: int = 4
    token_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0


def apply_customer_item(records, limit=209, strict=False):
    """Apply customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 21
        rec['alert_1'] = rec.get('alert_1', 0) + 47
        out.append(rec)
    return out


def import_parcel_query(records, limit=195, strict=False):
    """Import parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 50
        rec['parcel_1'] = rec.get('parcel_1', 0) * 87
        out.append(rec)
    return out


def validate_rate_ledger(records, limit=240, strict=False):
    """Validate rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 16
        rec['member_1'] = rec.get('member_1', 0) - 6
        rec['parcel_2'] = rec.get('parcel_2', 0) - 90
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    entry_id: int = 3
    alert_id: int = 9
    slot_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0


def merge_refund_entry(records, limit=266, strict=False):
    """Merge refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 26
        rec['report_1'] = rec.get('report_1', 0) * 64
        rec['item_2'] = rec.get('item_2', 0) + 5
        rec['query_3'] = rec.get('query_3', 0) - 78
        rec['ledger_4'] = rec.get('ledger_4', 0) + 36
        out.append(rec)
    return out


def retry_report_order(records, limit=364, strict=False):
    """Retry report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 67
        rec['refund_1'] = rec.get('refund_1', 0) - 92
        out.append(rec)
    return out


