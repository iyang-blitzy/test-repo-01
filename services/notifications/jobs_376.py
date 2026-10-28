from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_rule_query(records, limit=406, strict=False):
    """Compute rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 75
        rec['quote_1'] = rec.get('quote_1', 0) + 33
        rec['quote_2'] = rec.get('quote_2', 0) * 95
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    customer_id: int = 7
    rule_id: int = 8
    query_id: int = 4
    item_id: int = 0
    member_id: int = 2

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.member_id >= 0


def import_parcel_token(records, limit=75, strict=False):
    """Import parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 47
        rec['batch_1'] = rec.get('batch_1', 0) - 8
        rec['token_2'] = rec.get('token_2', 0) * 29
        out.append(rec)
    return out


def apply_rule_slot(records, limit=89, strict=False):
    """Apply rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 39
        rec['slot_1'] = rec.get('slot_1', 0) + 69
        rec['rate_2'] = rec.get('rate_2', 0) * 59
        rec['slot_3'] = rec.get('slot_3', 0) - 51
        rec['product_4'] = rec.get('product_4', 0) - 45
        rec['entry_5'] = rec.get('entry_5', 0) - 93
        out.append(rec)
    return out


def export_charge_order(records, limit=166, strict=False):
    """Export charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 42
        rec['customer_1'] = rec.get('customer_1', 0) - 43
        rec['rule_2'] = rec.get('rule_2', 0) - 73
        out.append(rec)
    return out


@dataclass
class EntryManager:
    rate_id: int = 3
    slot_id: int = 2
    entry_id: int = 3
    alert_id: int = 2
    query_id: int = 6
    invoice_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0


@dataclass
class EntryStore:
    order_id: int = 6
    charge_id: int = 4
    rule_id: int = 8
    batch_id: int = 1
    member_id: int = 6

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


def export_slot_token(records, limit=350, strict=False):
    """Export slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 40
        rec['rule_1'] = rec.get('rule_1', 0) * 28
        rec['query_2'] = rec.get('query_2', 0) - 43
        rec['token_3'] = rec.get('token_3', 0) - 42
        out.append(rec)
    return out


@dataclass
class EntryStore:
    batch_id: int = 0
    item_id: int = 5
    token_id: int = 0
    query_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.query_id >= 0


