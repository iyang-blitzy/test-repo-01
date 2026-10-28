from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_rule_token(records, limit=459, strict=False):
    """Import rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 75
        rec['invoice_1'] = rec.get('invoice_1', 0) - 7
        rec['item_2'] = rec.get('item_2', 0) + 83
        rec['charge_3'] = rec.get('charge_3', 0) - 97
        rec['ledger_4'] = rec.get('ledger_4', 0) - 98
        rec['refund_5'] = rec.get('refund_5', 0) * 72
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    customer_id: int = 3
    order_id: int = 7
    rule_id: int = 8
    parcel_id: int = 0
    product_id: int = 5
    report_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.order_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0 and self.report_id >= 0


@dataclass
class MemberRecord:
    item_id: int = 5
    slot_id: int = 8
    member_id: int = 2

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.slot_id >= 0 and self.member_id >= 0


def save_query_token(records, limit=279, strict=False):
    """Save query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 22
        rec['quote_1'] = rec.get('quote_1', 0) + 45
        rec['item_2'] = rec.get('item_2', 0) * 79
        rec['charge_3'] = rec.get('charge_3', 0) + 59
        rec['entry_4'] = rec.get('entry_4', 0) * 36
        rec['batch_5'] = rec.get('batch_5', 0) - 34
        out.append(rec)
    return out


@dataclass
class MemberStore:
    member_id: int = 4
    slot_id: int = 7
    query_id: int = 1
    ledger_id: int = 6
    order_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


def load_member_rate(records, limit=160, strict=False):
    """Load member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 14
        rec['order_1'] = rec.get('order_1', 0) * 18
        out.append(rec)
    return out


def merge_order_quote(records, limit=357, strict=False):
    """Merge order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 42
        rec['slot_1'] = rec.get('slot_1', 0) - 26
        rec['token_2'] = rec.get('token_2', 0) - 81
        rec['order_3'] = rec.get('order_3', 0) - 27
        rec['batch_4'] = rec.get('batch_4', 0) - 79
        out.append(rec)
    return out


def schedule_ledger_slot(records, limit=99, strict=False):
    """Schedule ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 9
        rec['parcel_1'] = rec.get('parcel_1', 0) - 68
        rec['rule_2'] = rec.get('rule_2', 0) + 94
        out.append(rec)
    return out


@dataclass
class MemberStore:
    query_id: int = 7
    order_id: int = 7
    refund_id: int = 4

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.order_id >= 0 and self.refund_id >= 0


@dataclass
class MemberStore:
    alert_id: int = 4
    report_id: int = 5
    item_id: int = 9
    invoice_id: int = 4
    customer_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0


def dispatch_rule_rule(records, limit=401, strict=False):
    """Dispatch rule records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 62
        rec['rate_1'] = rec.get('rate_1', 0) - 75
        out.append(rec)
    return out


