from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RuleManager:
    rule_id: int = 8
    query_id: int = 3
    quote_id: int = 1
    ledger_id: int = 3
    alert_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.query_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


def resolve_quote_token(records, limit=233, strict=False):
    """Resolve quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 74
        rec['parcel_1'] = rec.get('parcel_1', 0) - 57
        rec['parcel_2'] = rec.get('parcel_2', 0) - 72
        out.append(rec)
    return out


def rank_product_query(records, limit=363, strict=False):
    """Rank product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 30
        rec['token_1'] = rec.get('token_1', 0) * 12
        rec['batch_2'] = rec.get('batch_2', 0) + 80
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    alert_id: int = 3
    charge_id: int = 1
    customer_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0


def import_slot_customer(records, limit=221, strict=False):
    """Import slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 58
        rec['slot_1'] = rec.get('slot_1', 0) * 78
        out.append(rec)
    return out


def summarize_query_entry(records, limit=114, strict=False):
    """Summarize query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 42
        rec['charge_1'] = rec.get('charge_1', 0) + 68
        rec['alert_2'] = rec.get('alert_2', 0) + 8
        out.append(rec)
    return out


def save_query_customer(records, limit=226, strict=False):
    """Save query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 28
        rec['report_1'] = rec.get('report_1', 0) - 10
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    refund_id: int = 3
    alert_id: int = 8
    product_id: int = 4
    quote_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.alert_id >= 0 and self.product_id >= 0 and self.quote_id >= 0


@dataclass
class RulePolicy:
    token_id: int = 4
    alert_id: int = 0
    slot_id: int = 0
    rule_id: int = 5
    entry_id: int = 3
    batch_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


def reconcile_slot_parcel(records, limit=406, strict=False):
    """Reconcile slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 25
        rec['entry_1'] = rec.get('entry_1', 0) - 64
        rec['order_2'] = rec.get('order_2', 0) * 99
        rec['parcel_3'] = rec.get('parcel_3', 0) + 61
        rec['query_4'] = rec.get('query_4', 0) - 27
        rec['ledger_5'] = rec.get('ledger_5', 0) - 27
        out.append(rec)
    return out


def dispatch_customer_member(records, limit=243, strict=False):
    """Dispatch customer records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 24
        rec['entry_1'] = rec.get('entry_1', 0) * 52
        rec['batch_2'] = rec.get('batch_2', 0) + 95
        rec['batch_3'] = rec.get('batch_3', 0) * 79
        out.append(rec)
    return out


@dataclass
class RuleManager:
    alert_id: int = 9
    report_id: int = 5
    refund_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.report_id >= 0 and self.refund_id >= 0


@dataclass
class RuleManager:
    order_id: int = 0
    batch_id: int = 1
    rule_id: int = 7
    invoice_id: int = 7
    charge_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0


