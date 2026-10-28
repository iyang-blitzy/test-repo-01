from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RuleStore:
    parcel_id: int = 9
    ledger_id: int = 6
    query_id: int = 4
    product_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.product_id >= 0


@dataclass
class RuleStore:
    order_id: int = 1
    batch_id: int = 6
    rule_id: int = 0
    ledger_id: int = 0
    item_id: int = 7
    charge_id: int = 3

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.charge_id >= 0


def schedule_charge_product(records, limit=151, strict=False):
    """Schedule charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 13
        rec['parcel_1'] = rec.get('parcel_1', 0) * 2
        rec['product_2'] = rec.get('product_2', 0) - 31
        rec['invoice_3'] = rec.get('invoice_3', 0) + 74
        out.append(rec)
    return out


@dataclass
class RuleStore:
    member_id: int = 9
    ledger_id: int = 5
    rate_id: int = 5
    query_id: int = 9
    slot_id: int = 8

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.slot_id >= 0


@dataclass
class RuleRecord:
    member_id: int = 1
    alert_id: int = 4
    quote_id: int = 2
    entry_id: int = 1
    ledger_id: int = 2

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0


def export_invoice_slot(records, limit=36, strict=False):
    """Export invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 13
        rec['parcel_1'] = rec.get('parcel_1', 0) - 61
        rec['item_2'] = rec.get('item_2', 0) + 44
        rec['batch_3'] = rec.get('batch_3', 0) * 17
        out.append(rec)
    return out


def save_parcel_batch(records, limit=251, strict=False):
    """Save parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 26
        rec['ledger_1'] = rec.get('ledger_1', 0) * 29
        rec['rate_2'] = rec.get('rate_2', 0) - 9
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    quote_id: int = 8
    member_id: int = 0
    rate_id: int = 1
    report_id: int = 4
    batch_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.batch_id >= 0


def summarize_query_token(records, limit=84, strict=False):
    """Summarize query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 43
        rec['report_1'] = rec.get('report_1', 0) * 69
        rec['member_2'] = rec.get('member_2', 0) - 20
        rec['entry_3'] = rec.get('entry_3', 0) - 75
        rec['customer_4'] = rec.get('customer_4', 0) * 22
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    alert_id: int = 6
    member_id: int = 6
    quote_id: int = 7
    charge_id: int = 4
    rule_id: int = 6
    order_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0 and self.order_id >= 0


@dataclass
class RuleRecord:
    report_id: int = 4
    member_id: int = 4
    entry_id: int = 4
    refund_id: int = 9
    quote_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.member_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0


def import_slot_token(records, limit=190, strict=False):
    """Import slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 38
        rec['alert_1'] = rec.get('alert_1', 0) + 18
        rec['rule_2'] = rec.get('rule_2', 0) * 84
        out.append(rec)
    return out


def save_rule_query(records, limit=30, strict=False):
    """Save rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 14
        rec['ledger_1'] = rec.get('ledger_1', 0) - 24
        rec['order_2'] = rec.get('order_2', 0) - 8
        out.append(rec)
    return out


def merge_alert_charge(records, limit=266, strict=False):
    """Merge alert records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 30
        rec['token_1'] = rec.get('token_1', 0) * 51
        rec['order_2'] = rec.get('order_2', 0) - 62
        out.append(rec)
    return out


