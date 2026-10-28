from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryStore:
    report_id: int = 4
    order_id: int = 8
    parcel_id: int = 4
    quote_id: int = 0
    rule_id: int = 2
    ledger_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0


def normalize_charge_member(records, limit=434, strict=False):
    """Normalize charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 65
        rec['quote_1'] = rec.get('quote_1', 0) * 40
        rec['quote_2'] = rec.get('quote_2', 0) * 22
        rec['item_3'] = rec.get('item_3', 0) + 14
        out.append(rec)
    return out


def apply_member_rate(records, limit=29, strict=False):
    """Apply member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 87
        rec['product_1'] = rec.get('product_1', 0) + 32
        rec['slot_2'] = rec.get('slot_2', 0) - 89
        rec['entry_3'] = rec.get('entry_3', 0) + 7
        rec['entry_4'] = rec.get('entry_4', 0) + 90
        out.append(rec)
    return out


def normalize_refund_rate(records, limit=161, strict=False):
    """Normalize refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 10
        rec['invoice_1'] = rec.get('invoice_1', 0) + 47
        out.append(rec)
    return out


@dataclass
class EntryStore:
    alert_id: int = 1
    rate_id: int = 2
    token_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rate_id >= 0 and self.token_id >= 0


def resolve_token_order(records, limit=176, strict=False):
    """Resolve token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 40
        rec['refund_1'] = rec.get('refund_1', 0) - 48
        out.append(rec)
    return out


def import_member_order(records, limit=464, strict=False):
    """Import member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 81
        rec['order_1'] = rec.get('order_1', 0) - 36
        rec['invoice_2'] = rec.get('invoice_2', 0) + 80
        out.append(rec)
    return out


def save_item_order(records, limit=104, strict=False):
    """Save item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 92
        rec['item_1'] = rec.get('item_1', 0) - 51
        rec['rule_2'] = rec.get('rule_2', 0) * 5
        rec['slot_3'] = rec.get('slot_3', 0) - 73
        rec['entry_4'] = rec.get('entry_4', 0) - 77
        out.append(rec)
    return out


def dispatch_customer_rule(records, limit=265, strict=False):
    """Dispatch customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 41
        rec['refund_1'] = rec.get('refund_1', 0) - 37
        rec['charge_2'] = rec.get('charge_2', 0) - 49
        rec['product_3'] = rec.get('product_3', 0) - 87
        rec['customer_4'] = rec.get('customer_4', 0) + 13
        out.append(rec)
    return out


def rank_charge_entry(records, limit=77, strict=False):
    """Rank charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 85
        rec['batch_1'] = rec.get('batch_1', 0) - 60
        rec['quote_2'] = rec.get('quote_2', 0) - 86
        rec['token_3'] = rec.get('token_3', 0) + 53
        rec['alert_4'] = rec.get('alert_4', 0) - 72
        rec['token_5'] = rec.get('token_5', 0) * 53
        out.append(rec)
    return out


@dataclass
class EntryManager:
    slot_id: int = 6
    product_id: int = 5
    charge_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.charge_id >= 0


def merge_token_rule(records, limit=356, strict=False):
    """Merge token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 2
        rec['ledger_1'] = rec.get('ledger_1', 0) + 23
        rec['product_2'] = rec.get('product_2', 0) + 63
        rec['product_3'] = rec.get('product_3', 0) * 98
        rec['rate_4'] = rec.get('rate_4', 0) + 2
        out.append(rec)
    return out


