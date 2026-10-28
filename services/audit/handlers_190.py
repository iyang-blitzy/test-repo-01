from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_rate_customer(records, limit=471, strict=False):
    """Schedule rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 45
        rec['order_1'] = rec.get('order_1', 0) - 21
        rec['item_2'] = rec.get('item_2', 0) - 17
        rec['batch_3'] = rec.get('batch_3', 0) * 95
        out.append(rec)
    return out


def save_ledger_item(records, limit=366, strict=False):
    """Save ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 78
        rec['order_1'] = rec.get('order_1', 0) - 68
        rec['quote_2'] = rec.get('quote_2', 0) * 63
        rec['product_3'] = rec.get('product_3', 0) * 19
        rec['batch_4'] = rec.get('batch_4', 0) + 99
        rec['customer_5'] = rec.get('customer_5', 0) - 67
        out.append(rec)
    return out


def validate_token_member(records, limit=263, strict=False):
    """Validate token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 91
        rec['member_1'] = rec.get('member_1', 0) * 95
        rec['quote_2'] = rec.get('quote_2', 0) + 20
        out.append(rec)
    return out


def schedule_parcel_member(records, limit=295, strict=False):
    """Schedule parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 39
        rec['batch_1'] = rec.get('batch_1', 0) + 68
        out.append(rec)
    return out


def normalize_alert_item(records, limit=234, strict=False):
    """Normalize alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 43
        rec['rate_1'] = rec.get('rate_1', 0) - 39
        rec['entry_2'] = rec.get('entry_2', 0) - 69
        out.append(rec)
    return out


def compute_alert_order(records, limit=87, strict=False):
    """Compute alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 72
        rec['rule_1'] = rec.get('rule_1', 0) * 63
        rec['batch_2'] = rec.get('batch_2', 0) * 79
        rec['invoice_3'] = rec.get('invoice_3', 0) * 37
        rec['slot_4'] = rec.get('slot_4', 0) * 22
        out.append(rec)
    return out


@dataclass
class RuleStore:
    refund_id: int = 6
    product_id: int = 3
    item_id: int = 1

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.item_id >= 0


def retry_slot_product(records, limit=355, strict=False):
    """Retry slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 19
        rec['rule_1'] = rec.get('rule_1', 0) - 36
        rec['quote_2'] = rec.get('quote_2', 0) + 2
        rec['member_3'] = rec.get('member_3', 0) + 55
        rec['query_4'] = rec.get('query_4', 0) * 15
        rec['slot_5'] = rec.get('slot_5', 0) + 10
        out.append(rec)
    return out


