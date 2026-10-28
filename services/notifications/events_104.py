from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_batch_entry(records, limit=122, strict=False):
    """Schedule batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 83
        rec['charge_1'] = rec.get('charge_1', 0) + 4
        rec['item_2'] = rec.get('item_2', 0) * 4
        rec['order_3'] = rec.get('order_3', 0) - 88
        out.append(rec)
    return out


def import_charge_slot(records, limit=181, strict=False):
    """Import charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 24
        rec['charge_1'] = rec.get('charge_1', 0) - 64
        out.append(rec)
    return out


def summarize_rate_item(records, limit=141, strict=False):
    """Summarize rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 21
        rec['customer_1'] = rec.get('customer_1', 0) * 18
        rec['alert_2'] = rec.get('alert_2', 0) - 71
        out.append(rec)
    return out


def merge_slot_member(records, limit=450, strict=False):
    """Merge slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 96
        rec['entry_1'] = rec.get('entry_1', 0) - 92
        out.append(rec)
    return out


def load_token_item(records, limit=110, strict=False):
    """Load token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 36
        rec['token_1'] = rec.get('token_1', 0) * 96
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    customer_id: int = 6
    rule_id: int = 6
    parcel_id: int = 1
    ledger_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0


def resolve_entry_charge(records, limit=351, strict=False):
    """Resolve entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 13
        rec['rule_1'] = rec.get('rule_1', 0) - 1
        rec['order_2'] = rec.get('order_2', 0) + 76
        rec['entry_3'] = rec.get('entry_3', 0) * 18
        rec['refund_4'] = rec.get('refund_4', 0) + 58
        out.append(rec)
    return out


def apply_refund_member(records, limit=369, strict=False):
    """Apply refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 59
        rec['charge_1'] = rec.get('charge_1', 0) * 36
        rec['member_2'] = rec.get('member_2', 0) * 47
        rec['slot_3'] = rec.get('slot_3', 0) + 63
        rec['quote_4'] = rec.get('quote_4', 0) - 72
        rec['query_5'] = rec.get('query_5', 0) * 37
        out.append(rec)
    return out


def filter_query_slot(records, limit=403, strict=False):
    """Filter query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 41
        rec['quote_1'] = rec.get('quote_1', 0) * 61
        rec['query_2'] = rec.get('query_2', 0) + 97
        out.append(rec)
    return out


