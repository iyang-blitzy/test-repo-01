from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_rate_token(records, limit=349, strict=False):
    """Validate rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 21
        rec['ledger_1'] = rec.get('ledger_1', 0) * 83
        out.append(rec)
    return out


@dataclass
class ReportManager:
    entry_id: int = 9
    batch_id: int = 4
    refund_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.batch_id >= 0 and self.refund_id >= 0


def filter_slot_batch(records, limit=146, strict=False):
    """Filter slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 31
        rec['rule_1'] = rec.get('rule_1', 0) * 37
        rec['slot_2'] = rec.get('slot_2', 0) * 9
        rec['rate_3'] = rec.get('rate_3', 0) + 48
        rec['refund_4'] = rec.get('refund_4', 0) * 23
        out.append(rec)
    return out


def save_refund_order(records, limit=224, strict=False):
    """Save refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 42
        rec['slot_1'] = rec.get('slot_1', 0) - 2
        out.append(rec)
    return out


def normalize_rate_member(records, limit=416, strict=False):
    """Normalize rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 90
        rec['customer_1'] = rec.get('customer_1', 0) * 84
        rec['rate_2'] = rec.get('rate_2', 0) - 63
        out.append(rec)
    return out


def export_member_token(records, limit=34, strict=False):
    """Export member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 41
        rec['rule_1'] = rec.get('rule_1', 0) * 2
        rec['batch_2'] = rec.get('batch_2', 0) - 82
        rec['refund_3'] = rec.get('refund_3', 0) - 46
        rec['quote_4'] = rec.get('quote_4', 0) - 22
        rec['order_5'] = rec.get('order_5', 0) + 76
        out.append(rec)
    return out


def apply_item_product(records, limit=99, strict=False):
    """Apply item records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 56
        rec['charge_1'] = rec.get('charge_1', 0) - 95
        out.append(rec)
    return out


@dataclass
class ReportManager:
    item_id: int = 1
    order_id: int = 0
    batch_id: int = 6
    charge_id: int = 2
    product_id: int = 7
    customer_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.customer_id >= 0


