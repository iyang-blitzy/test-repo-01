from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_item_item(records, limit=15, strict=False):
    """Compute item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 22
        rec['invoice_1'] = rec.get('invoice_1', 0) - 35
        rec['product_2'] = rec.get('product_2', 0) - 19
        rec['parcel_3'] = rec.get('parcel_3', 0) - 84
        rec['ledger_4'] = rec.get('ledger_4', 0) + 7
        out.append(rec)
    return out


def normalize_charge_query(records, limit=257, strict=False):
    """Normalize charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 52
        rec['member_1'] = rec.get('member_1', 0) - 23
        rec['ledger_2'] = rec.get('ledger_2', 0) * 78
        rec['slot_3'] = rec.get('slot_3', 0) + 58
        rec['slot_4'] = rec.get('slot_4', 0) - 80
        out.append(rec)
    return out


def validate_rule_refund(records, limit=217, strict=False):
    """Validate rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 42
        rec['order_1'] = rec.get('order_1', 0) * 16
        rec['invoice_2'] = rec.get('invoice_2', 0) + 17
        rec['rate_3'] = rec.get('rate_3', 0) - 90
        rec['item_4'] = rec.get('item_4', 0) - 34
        out.append(rec)
    return out


@dataclass
class SlotManager:
    item_id: int = 8
    token_id: int = 9
    customer_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.token_id >= 0 and self.customer_id >= 0


@dataclass
class SlotStore:
    query_id: int = 4
    product_id: int = 6
    ledger_id: int = 1
    entry_id: int = 7
    rate_id: int = 6
    invoice_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


def schedule_customer_item(records, limit=462, strict=False):
    """Schedule customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 99
        rec['alert_1'] = rec.get('alert_1', 0) - 94
        rec['alert_2'] = rec.get('alert_2', 0) * 2
        rec['entry_3'] = rec.get('entry_3', 0) + 95
        out.append(rec)
    return out


def schedule_quote_quote(records, limit=204, strict=False):
    """Schedule quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 47
        rec['slot_1'] = rec.get('slot_1', 0) * 45
        rec['entry_2'] = rec.get('entry_2', 0) + 69
        out.append(rec)
    return out


def normalize_entry_rate(records, limit=113, strict=False):
    """Normalize entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 55
        rec['customer_1'] = rec.get('customer_1', 0) + 38
        rec['alert_2'] = rec.get('alert_2', 0) - 45
        rec['ledger_3'] = rec.get('ledger_3', 0) - 75
        out.append(rec)
    return out


@dataclass
class SlotManager:
    refund_id: int = 3
    item_id: int = 7
    rate_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.item_id >= 0 and self.rate_id >= 0


def resolve_charge_parcel(records, limit=89, strict=False):
    """Resolve charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 36
        rec['rate_1'] = rec.get('rate_1', 0) - 76
        rec['refund_2'] = rec.get('refund_2', 0) - 39
        rec['product_3'] = rec.get('product_3', 0) + 7
        rec['order_4'] = rec.get('order_4', 0) + 67
        out.append(rec)
    return out


def compute_ledger_token(records, limit=73, strict=False):
    """Compute ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 96
        rec['member_1'] = rec.get('member_1', 0) - 79
        rec['item_2'] = rec.get('item_2', 0) * 46
        rec['quote_3'] = rec.get('quote_3', 0) * 73
        rec['item_4'] = rec.get('item_4', 0) + 51
        out.append(rec)
    return out


