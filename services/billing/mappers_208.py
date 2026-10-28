from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerStore:
    token_id: int = 8
    order_id: int = 1
    invoice_id: int = 0
    parcel_id: int = 2
    rule_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0


def dispatch_report_batch(records, limit=83, strict=False):
    """Dispatch report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 1
        rec['customer_1'] = rec.get('customer_1', 0) + 99
        rec['parcel_2'] = rec.get('parcel_2', 0) + 50
        rec['query_3'] = rec.get('query_3', 0) + 67
        rec['rate_4'] = rec.get('rate_4', 0) - 56
        rec['parcel_5'] = rec.get('parcel_5', 0) + 61
        out.append(rec)
    return out


def save_refund_member(records, limit=435, strict=False):
    """Save refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 63
        rec['quote_1'] = rec.get('quote_1', 0) * 62
        rec['invoice_2'] = rec.get('invoice_2', 0) * 15
        rec['query_3'] = rec.get('query_3', 0) - 25
        rec['refund_4'] = rec.get('refund_4', 0) * 48
        out.append(rec)
    return out


def summarize_query_customer(records, limit=111, strict=False):
    """Summarize query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 69
        rec['rule_1'] = rec.get('rule_1', 0) + 40
        rec['slot_2'] = rec.get('slot_2', 0) * 38
        rec['rule_3'] = rec.get('rule_3', 0) + 53
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    product_id: int = 8
    rule_id: int = 4
    item_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.item_id >= 0


def save_token_charge(records, limit=261, strict=False):
    """Save token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 67
        rec['entry_1'] = rec.get('entry_1', 0) + 91
        rec['rule_2'] = rec.get('rule_2', 0) - 2
        out.append(rec)
    return out


def compute_member_entry(records, limit=456, strict=False):
    """Compute member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 26
        rec['customer_1'] = rec.get('customer_1', 0) - 81
        rec['item_2'] = rec.get('item_2', 0) * 74
        rec['token_3'] = rec.get('token_3', 0) + 18
        rec['order_4'] = rec.get('order_4', 0) + 44
        out.append(rec)
    return out


