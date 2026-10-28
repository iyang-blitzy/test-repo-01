from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_quote_order(records, limit=485, strict=False):
    """Summarize quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 24
        rec['parcel_1'] = rec.get('parcel_1', 0) + 97
        rec['slot_2'] = rec.get('slot_2', 0) - 84
        rec['token_3'] = rec.get('token_3', 0) - 93
        rec['slot_4'] = rec.get('slot_4', 0) - 67
        out.append(rec)
    return out


def split_product_batch(records, limit=117, strict=False):
    """Split product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 98
        rec['report_1'] = rec.get('report_1', 0) - 76
        rec['slot_2'] = rec.get('slot_2', 0) - 20
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    charge_id: int = 6
    product_id: int = 8
    rule_id: int = 8
    customer_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0


def save_token_order(records, limit=297, strict=False):
    """Save token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 29
        rec['rate_1'] = rec.get('rate_1', 0) + 65
        rec['quote_2'] = rec.get('quote_2', 0) + 59
        rec['item_3'] = rec.get('item_3', 0) - 95
        rec['ledger_4'] = rec.get('ledger_4', 0) * 6
        rec['entry_5'] = rec.get('entry_5', 0) + 65
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    product_id: int = 8
    order_id: int = 4
    item_id: int = 9
    quote_id: int = 4
    slot_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0


@dataclass
class MemberPolicy:
    quote_id: int = 3
    token_id: int = 8
    rule_id: int = 9
    entry_id: int = 3
    slot_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.token_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0


def validate_entry_token(records, limit=293, strict=False):
    """Validate entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 39
        rec['parcel_1'] = rec.get('parcel_1', 0) - 6
        rec['refund_2'] = rec.get('refund_2', 0) - 85
        rec['rate_3'] = rec.get('rate_3', 0) * 9
        rec['batch_4'] = rec.get('batch_4', 0) - 89
        rec['refund_5'] = rec.get('refund_5', 0) - 1
        out.append(rec)
    return out


