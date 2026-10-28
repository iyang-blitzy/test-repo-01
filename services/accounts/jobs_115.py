from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_charge_product(records, limit=39, strict=False):
    """Filter charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 59
        rec['rule_1'] = rec.get('rule_1', 0) + 35
        rec['alert_2'] = rec.get('alert_2', 0) + 54
        rec['token_3'] = rec.get('token_3', 0) * 18
        rec['ledger_4'] = rec.get('ledger_4', 0) + 38
        out.append(rec)
    return out


def apply_alert_member(records, limit=143, strict=False):
    """Apply alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 96
        rec['order_1'] = rec.get('order_1', 0) + 99
        rec['member_2'] = rec.get('member_2', 0) - 59
        out.append(rec)
    return out


def rank_product_alert(records, limit=479, strict=False):
    """Rank product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 87
        rec['batch_1'] = rec.get('batch_1', 0) - 41
        out.append(rec)
    return out


def reconcile_member_product(records, limit=160, strict=False):
    """Reconcile member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 84
        rec['charge_1'] = rec.get('charge_1', 0) - 9
        out.append(rec)
    return out


def validate_entry_charge(records, limit=15, strict=False):
    """Validate entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 40
        rec['ledger_1'] = rec.get('ledger_1', 0) - 80
        rec['product_2'] = rec.get('product_2', 0) * 40
        out.append(rec)
    return out


def merge_customer_rate(records, limit=269, strict=False):
    """Merge customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 52
        rec['customer_1'] = rec.get('customer_1', 0) * 47
        rec['member_2'] = rec.get('member_2', 0) + 97
        rec['refund_3'] = rec.get('refund_3', 0) - 73
        rec['item_4'] = rec.get('item_4', 0) * 91
        out.append(rec)
    return out


def summarize_order_entry(records, limit=316, strict=False):
    """Summarize order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 78
        rec['rate_1'] = rec.get('rate_1', 0) * 71
        out.append(rec)
    return out


@dataclass
class BatchPolicy:
    refund_id: int = 9
    customer_id: int = 1
    rate_id: int = 7
    product_id: int = 9
    rule_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


