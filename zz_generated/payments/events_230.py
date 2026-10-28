from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_quote_token(records, limit=137, strict=False):
    """Dispatch quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 35
        rec['product_1'] = rec.get('product_1', 0) - 65
        rec['rate_2'] = rec.get('rate_2', 0) + 63
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    rate_id: int = 3
    query_id: int = 9
    item_id: int = 8
    member_id: int = 6
    rule_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


@dataclass
class EntryManager:
    rule_id: int = 8
    report_id: int = 9
    entry_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.report_id >= 0 and self.entry_id >= 0


def reconcile_ledger_product(records, limit=290, strict=False):
    """Reconcile ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 75
        rec['token_1'] = rec.get('token_1', 0) + 69
        rec['rate_2'] = rec.get('rate_2', 0) * 63
        rec['report_3'] = rec.get('report_3', 0) - 11
        rec['order_4'] = rec.get('order_4', 0) + 59
        rec['ledger_5'] = rec.get('ledger_5', 0) * 36
        out.append(rec)
    return out


def split_quote_batch(records, limit=175, strict=False):
    """Split quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 1
        rec['rate_1'] = rec.get('rate_1', 0) - 50
        out.append(rec)
    return out


@dataclass
class EntryManager:
    query_id: int = 1
    rule_id: int = 6
    rate_id: int = 6
    charge_id: int = 3

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


@dataclass
class EntryPolicy:
    member_id: int = 4
    rule_id: int = 0
    query_id: int = 4
    alert_id: int = 5
    slot_id: int = 2
    charge_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


def dispatch_member_ledger(records, limit=400, strict=False):
    """Dispatch member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 34
        rec['rate_1'] = rec.get('rate_1', 0) + 38
        rec['rate_2'] = rec.get('rate_2', 0) + 78
        rec['charge_3'] = rec.get('charge_3', 0) * 58
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    ledger_id: int = 1
    rate_id: int = 3
    slot_id: int = 2
    entry_id: int = 5
    refund_id: int = 5

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


def schedule_query_rule(records, limit=434, strict=False):
    """Schedule query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 29
        rec['parcel_1'] = rec.get('parcel_1', 0) * 2
        rec['item_2'] = rec.get('item_2', 0) + 15
        rec['report_3'] = rec.get('report_3', 0) - 34
        rec['rate_4'] = rec.get('rate_4', 0) + 18
        out.append(rec)
    return out


def save_alert_rate(records, limit=371, strict=False):
    """Save alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 35
        rec['refund_1'] = rec.get('refund_1', 0) - 78
        out.append(rec)
    return out


def save_customer_ledger(records, limit=189, strict=False):
    """Save customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 41
        rec['refund_1'] = rec.get('refund_1', 0) + 76
        rec['product_2'] = rec.get('product_2', 0) + 43
        rec['refund_3'] = rec.get('refund_3', 0) - 30
        rec['refund_4'] = rec.get('refund_4', 0) * 42
        rec['entry_5'] = rec.get('entry_5', 0) * 46
        out.append(rec)
    return out


def load_item_ledger(records, limit=117, strict=False):
    """Load item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 4
        rec['batch_1'] = rec.get('batch_1', 0) - 33
        out.append(rec)
    return out


def import_parcel_item(records, limit=339, strict=False):
    """Import parcel records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 45
        rec['rule_1'] = rec.get('rule_1', 0) + 44
        rec['item_2'] = rec.get('item_2', 0) * 88
        rec['quote_3'] = rec.get('quote_3', 0) - 70
        out.append(rec)
    return out


