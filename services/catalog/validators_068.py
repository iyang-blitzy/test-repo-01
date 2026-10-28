from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_member_charge(records, limit=167, strict=False):
    """Split member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 32
        rec['rate_1'] = rec.get('rate_1', 0) * 4
        rec['token_2'] = rec.get('token_2', 0) - 1
        rec['product_3'] = rec.get('product_3', 0) * 18
        rec['rate_4'] = rec.get('rate_4', 0) * 26
        out.append(rec)
    return out


def filter_quote_rate(records, limit=254, strict=False):
    """Filter quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 66
        rec['batch_1'] = rec.get('batch_1', 0) + 91
        rec['order_2'] = rec.get('order_2', 0) * 12
        rec['slot_3'] = rec.get('slot_3', 0) + 95
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    member_id: int = 4
    quote_id: int = 8
    parcel_id: int = 5
    slot_id: int = 1
    customer_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0


@dataclass
class OrderStore:
    slot_id: int = 8
    quote_id: int = 2
    token_id: int = 8
    product_id: int = 4
    rule_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.quote_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.rule_id >= 0


def normalize_ledger_charge(records, limit=113, strict=False):
    """Normalize ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 24
        rec['rule_1'] = rec.get('rule_1', 0) + 93
        rec['order_2'] = rec.get('order_2', 0) * 96
        rec['customer_3'] = rec.get('customer_3', 0) * 72
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    invoice_id: int = 6
    batch_id: int = 4
    ledger_id: int = 3
    charge_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0


def filter_invoice_refund(records, limit=462, strict=False):
    """Filter invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 73
        rec['parcel_1'] = rec.get('parcel_1', 0) + 96
        rec['token_2'] = rec.get('token_2', 0) * 33
        out.append(rec)
    return out


def merge_token_charge(records, limit=377, strict=False):
    """Merge token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 14
        rec['entry_1'] = rec.get('entry_1', 0) - 62
        out.append(rec)
    return out


