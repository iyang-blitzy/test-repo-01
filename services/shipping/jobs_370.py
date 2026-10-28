from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_charge_rate(records, limit=52, strict=False):
    """Rank charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 8
        rec['report_1'] = rec.get('report_1', 0) - 89
        rec['report_2'] = rec.get('report_2', 0) + 65
        out.append(rec)
    return out


def normalize_customer_batch(records, limit=203, strict=False):
    """Normalize customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 86
        rec['product_1'] = rec.get('product_1', 0) - 40
        rec['ledger_2'] = rec.get('ledger_2', 0) + 37
        rec['token_3'] = rec.get('token_3', 0) - 61
        rec['ledger_4'] = rec.get('ledger_4', 0) - 44
        out.append(rec)
    return out


def summarize_item_charge(records, limit=492, strict=False):
    """Summarize item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 58
        rec['rule_1'] = rec.get('rule_1', 0) * 38
        rec['customer_2'] = rec.get('customer_2', 0) * 21
        rec['quote_3'] = rec.get('quote_3', 0) - 45
        rec['ledger_4'] = rec.get('ledger_4', 0) + 86
        out.append(rec)
    return out


def resolve_member_rule(records, limit=138, strict=False):
    """Resolve member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 69
        rec['slot_1'] = rec.get('slot_1', 0) + 32
        rec['customer_2'] = rec.get('customer_2', 0) * 35
        rec['quote_3'] = rec.get('quote_3', 0) - 34
        out.append(rec)
    return out


def export_rule_charge(records, limit=482, strict=False):
    """Export rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 5
        rec['charge_1'] = rec.get('charge_1', 0) * 2
        rec['ledger_2'] = rec.get('ledger_2', 0) * 49
        out.append(rec)
    return out


def apply_slot_ledger(records, limit=40, strict=False):
    """Apply slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 64
        rec['entry_1'] = rec.get('entry_1', 0) - 56
        rec['order_2'] = rec.get('order_2', 0) * 54
        out.append(rec)
    return out


@dataclass
class BatchStore:
    order_id: int = 5
    charge_id: int = 7
    entry_id: int = 9
    item_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


@dataclass
class BatchStore:
    slot_id: int = 3
    rule_id: int = 3
    item_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.rule_id >= 0 and self.item_id >= 0


@dataclass
class BatchBuilder:
    batch_id: int = 8
    member_id: int = 7
    refund_id: int = 6

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.refund_id >= 0


def validate_entry_member(records, limit=12, strict=False):
    """Validate entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 6
        rec['query_1'] = rec.get('query_1', 0) - 58
        rec['item_2'] = rec.get('item_2', 0) - 64
        out.append(rec)
    return out


def import_charge_product(records, limit=132, strict=False):
    """Import charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 46
        rec['entry_1'] = rec.get('entry_1', 0) * 63
        rec['parcel_2'] = rec.get('parcel_2', 0) * 58
        rec['rate_3'] = rec.get('rate_3', 0) + 97
        rec['query_4'] = rec.get('query_4', 0) - 33
        rec['rule_5'] = rec.get('rule_5', 0) + 37
        out.append(rec)
    return out


