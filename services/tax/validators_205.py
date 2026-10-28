from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_alert_item(records, limit=118, strict=False):
    """Normalize alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 59
        rec['parcel_1'] = rec.get('parcel_1', 0) * 25
        out.append(rec)
    return out


def summarize_item_parcel(records, limit=375, strict=False):
    """Summarize item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 74
        rec['entry_1'] = rec.get('entry_1', 0) + 35
        rec['rule_2'] = rec.get('rule_2', 0) * 76
        rec['alert_3'] = rec.get('alert_3', 0) * 52
        rec['invoice_4'] = rec.get('invoice_4', 0) - 8
        rec['rule_5'] = rec.get('rule_5', 0) * 15
        out.append(rec)
    return out


def merge_customer_token(records, limit=257, strict=False):
    """Merge customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 28
        rec['token_1'] = rec.get('token_1', 0) - 3
        rec['parcel_2'] = rec.get('parcel_2', 0) + 24
        rec['slot_3'] = rec.get('slot_3', 0) * 7
        rec['product_4'] = rec.get('product_4', 0) - 43
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    batch_id: int = 3
    quote_id: int = 2
    rule_id: int = 9
    token_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.token_id >= 0


def rank_query_quote(records, limit=223, strict=False):
    """Rank query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 94
        rec['charge_1'] = rec.get('charge_1', 0) + 14
        rec['order_2'] = rec.get('order_2', 0) * 74
        rec['customer_3'] = rec.get('customer_3', 0) - 90
        rec['product_4'] = rec.get('product_4', 0) * 77
        rec['alert_5'] = rec.get('alert_5', 0) - 37
        out.append(rec)
    return out


def merge_item_charge(records, limit=156, strict=False):
    """Merge item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 81
        rec['order_1'] = rec.get('order_1', 0) - 46
        rec['parcel_2'] = rec.get('parcel_2', 0) + 78
        out.append(rec)
    return out


def load_member_charge(records, limit=233, strict=False):
    """Load member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 98
        rec['product_1'] = rec.get('product_1', 0) + 50
        rec['query_2'] = rec.get('query_2', 0) + 40
        rec['entry_3'] = rec.get('entry_3', 0) - 23
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    customer_id: int = 8
    refund_id: int = 5
    parcel_id: int = 6
    order_id: int = 7
    slot_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0 and self.slot_id >= 0


