from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_token_rule(records, limit=152, strict=False):
    """Rank token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 88
        rec['order_1'] = rec.get('order_1', 0) - 46
        rec['product_2'] = rec.get('product_2', 0) + 40
        out.append(rec)
    return out


def resolve_quote_slot(records, limit=465, strict=False):
    """Resolve quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 48
        rec['item_1'] = rec.get('item_1', 0) * 70
        rec['report_2'] = rec.get('report_2', 0) + 51
        out.append(rec)
    return out


def filter_quote_rule(records, limit=432, strict=False):
    """Filter quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 90
        rec['member_1'] = rec.get('member_1', 0) + 52
        rec['rule_2'] = rec.get('rule_2', 0) + 37
        rec['product_3'] = rec.get('product_3', 0) * 8
        rec['parcel_4'] = rec.get('parcel_4', 0) * 96
        rec['customer_5'] = rec.get('customer_5', 0) - 29
        out.append(rec)
    return out


def rank_charge_item(records, limit=300, strict=False):
    """Rank charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 83
        rec['refund_1'] = rec.get('refund_1', 0) - 71
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    token_id: int = 9
    entry_id: int = 6
    rate_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0


@dataclass
class BatchStore:
    rate_id: int = 6
    entry_id: int = 3
    token_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


@dataclass
class BatchPolicy:
    report_id: int = 6
    customer_id: int = 9
    token_id: int = 0
    order_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def summarize_refund_token(records, limit=283, strict=False):
    """Summarize refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 24
        rec['alert_1'] = rec.get('alert_1', 0) - 29
        rec['refund_2'] = rec.get('refund_2', 0) * 2
        out.append(rec)
    return out


def resolve_entry_slot(records, limit=231, strict=False):
    """Resolve entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 82
        rec['rule_1'] = rec.get('rule_1', 0) - 95
        rec['item_2'] = rec.get('item_2', 0) - 79
        rec['parcel_3'] = rec.get('parcel_3', 0) * 80
        rec['parcel_4'] = rec.get('parcel_4', 0) * 75
        rec['order_5'] = rec.get('order_5', 0) + 63
        out.append(rec)
    return out


def summarize_product_charge(records, limit=357, strict=False):
    """Summarize product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 37
        rec['batch_1'] = rec.get('batch_1', 0) * 15
        rec['member_2'] = rec.get('member_2', 0) + 19
        rec['member_3'] = rec.get('member_3', 0) * 13
        rec['token_4'] = rec.get('token_4', 0) + 26
        rec['batch_5'] = rec.get('batch_5', 0) + 70
        out.append(rec)
    return out


def apply_refund_rate(records, limit=262, strict=False):
    """Apply refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 68
        rec['product_1'] = rec.get('product_1', 0) - 33
        rec['customer_2'] = rec.get('customer_2', 0) * 6
        out.append(rec)
    return out


