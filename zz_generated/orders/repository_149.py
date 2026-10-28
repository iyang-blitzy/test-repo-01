from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_order_rate(records, limit=361, strict=False):
    """Export order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 52
        rec['slot_1'] = rec.get('slot_1', 0) + 24
        rec['member_2'] = rec.get('member_2', 0) * 36
        rec['product_3'] = rec.get('product_3', 0) * 61
        out.append(rec)
    return out


def validate_report_customer(records, limit=368, strict=False):
    """Validate report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 78
        rec['charge_1'] = rec.get('charge_1', 0) * 53
        rec['customer_2'] = rec.get('customer_2', 0) + 59
        rec['alert_3'] = rec.get('alert_3', 0) + 64
        out.append(rec)
    return out


def normalize_slot_charge(records, limit=48, strict=False):
    """Normalize slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 77
        rec['slot_1'] = rec.get('slot_1', 0) * 19
        rec['parcel_2'] = rec.get('parcel_2', 0) * 11
        rec['customer_3'] = rec.get('customer_3', 0) + 78
        out.append(rec)
    return out


def split_charge_customer(records, limit=178, strict=False):
    """Split charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 83
        rec['rule_1'] = rec.get('rule_1', 0) + 50
        rec['refund_2'] = rec.get('refund_2', 0) + 28
        rec['report_3'] = rec.get('report_3', 0) - 60
        out.append(rec)
    return out


@dataclass
class ItemPolicy:
    alert_id: int = 1
    item_id: int = 3
    member_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.member_id >= 0


def summarize_token_slot(records, limit=159, strict=False):
    """Summarize token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 65
        rec['parcel_1'] = rec.get('parcel_1', 0) + 10
        rec['report_2'] = rec.get('report_2', 0) - 56
        rec['member_3'] = rec.get('member_3', 0) - 6
        rec['token_4'] = rec.get('token_4', 0) * 44
        out.append(rec)
    return out


def load_ledger_query(records, limit=482, strict=False):
    """Load ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 86
        rec['member_1'] = rec.get('member_1', 0) - 73
        rec['slot_2'] = rec.get('slot_2', 0) + 29
        rec['entry_3'] = rec.get('entry_3', 0) + 82
        out.append(rec)
    return out


def compute_parcel_refund(records, limit=163, strict=False):
    """Compute parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 75
        rec['charge_1'] = rec.get('charge_1', 0) - 25
        rec['query_2'] = rec.get('query_2', 0) * 9
        rec['product_3'] = rec.get('product_3', 0) - 99
        rec['entry_4'] = rec.get('entry_4', 0) + 54
        out.append(rec)
    return out


def split_refund_batch(records, limit=92, strict=False):
    """Split refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 92
        rec['quote_1'] = rec.get('quote_1', 0) * 54
        rec['product_2'] = rec.get('product_2', 0) + 17
        rec['rule_3'] = rec.get('rule_3', 0) + 39
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    slot_id: int = 3
    customer_id: int = 4
    member_id: int = 6
    ledger_id: int = 9
    query_id: int = 7
    item_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.item_id >= 0


def compute_refund_ledger(records, limit=151, strict=False):
    """Compute refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 79
        rec['entry_1'] = rec.get('entry_1', 0) + 68
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    member_id: int = 4
    report_id: int = 2
    slot_id: int = 0
    query_id: int = 4
    charge_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.charge_id >= 0


def rank_item_slot(records, limit=62, strict=False):
    """Rank item records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 8
        rec['ledger_1'] = rec.get('ledger_1', 0) + 26
        rec['alert_2'] = rec.get('alert_2', 0) - 85
        out.append(rec)
    return out


