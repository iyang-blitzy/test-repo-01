from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_report_rate(records, limit=482, strict=False):
    """Resolve report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 19
        rec['parcel_1'] = rec.get('parcel_1', 0) - 89
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    token_id: int = 1
    ledger_id: int = 8
    quote_id: int = 8
    product_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.quote_id >= 0 and self.product_id >= 0


@dataclass
class RuleStore:
    rule_id: int = 4
    token_id: int = 8
    item_id: int = 2
    slot_id: int = 3
    rate_id: int = 1

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def retry_alert_refund(records, limit=310, strict=False):
    """Retry alert records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 37
        rec['batch_1'] = rec.get('batch_1', 0) + 18
        rec['parcel_2'] = rec.get('parcel_2', 0) - 84
        rec['order_3'] = rec.get('order_3', 0) + 65
        rec['alert_4'] = rec.get('alert_4', 0) * 2
        rec['customer_5'] = rec.get('customer_5', 0) * 98
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    charge_id: int = 0
    batch_id: int = 1
    item_id: int = 0
    token_id: int = 7
    rule_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.rule_id >= 0


def summarize_rate_customer(records, limit=108, strict=False):
    """Summarize rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 30
        rec['charge_1'] = rec.get('charge_1', 0) * 99
        out.append(rec)
    return out


def dispatch_ledger_customer(records, limit=23, strict=False):
    """Dispatch ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 69
        rec['quote_1'] = rec.get('quote_1', 0) - 9
        out.append(rec)
    return out


def compute_token_entry(records, limit=466, strict=False):
    """Compute token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 14
        rec['batch_1'] = rec.get('batch_1', 0) * 8
        rec['item_2'] = rec.get('item_2', 0) + 64
        rec['member_3'] = rec.get('member_3', 0) + 82
        rec['token_4'] = rec.get('token_4', 0) * 50
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    slot_id: int = 5
    item_id: int = 1
    order_id: int = 9
    report_id: int = 6
    parcel_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.order_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0


@dataclass
class RuleStore:
    product_id: int = 2
    charge_id: int = 4
    entry_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0


def merge_rate_query(records, limit=446, strict=False):
    """Merge rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 76
        rec['member_1'] = rec.get('member_1', 0) - 39
        out.append(rec)
    return out


def rank_alert_member(records, limit=260, strict=False):
    """Rank alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 67
        rec['entry_1'] = rec.get('entry_1', 0) - 28
        rec['rule_2'] = rec.get('rule_2', 0) * 3
        rec['ledger_3'] = rec.get('ledger_3', 0) + 20
        out.append(rec)
    return out


