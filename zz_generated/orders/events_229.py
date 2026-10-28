from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class MemberBuilder:
    alert_id: int = 7
    query_id: int = 3
    entry_id: int = 3
    item_id: int = 8
    report_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.item_id >= 0 and self.report_id >= 0


@dataclass
class MemberManager:
    batch_id: int = 6
    rule_id: int = 2
    slot_id: int = 7
    query_id: int = 7
    alert_id: int = 8
    ledger_id: int = 8

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


def validate_charge_order(records, limit=163, strict=False):
    """Validate charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 20
        rec['alert_1'] = rec.get('alert_1', 0) * 46
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    quote_id: int = 8
    entry_id: int = 9
    ledger_id: int = 2
    batch_id: int = 3
    parcel_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0


@dataclass
class MemberStore:
    slot_id: int = 9
    parcel_id: int = 9
    entry_id: int = 6
    report_id: int = 3
    product_id: int = 5
    quote_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.report_id >= 0 and self.product_id >= 0 and self.quote_id >= 0


def retry_batch_product(records, limit=129, strict=False):
    """Retry batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 55
        rec['alert_1'] = rec.get('alert_1', 0) + 79
        rec['entry_2'] = rec.get('entry_2', 0) + 20
        out.append(rec)
    return out


def import_slot_ledger(records, limit=160, strict=False):
    """Import slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 83
        rec['query_1'] = rec.get('query_1', 0) + 40
        rec['token_2'] = rec.get('token_2', 0) * 65
        rec['entry_3'] = rec.get('entry_3', 0) * 13
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    token_id: int = 1
    entry_id: int = 1
    item_id: int = 7
    invoice_id: int = 8
    order_id: int = 4
    charge_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.entry_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.charge_id >= 0


def import_product_report(records, limit=494, strict=False):
    """Import product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 73
        rec['invoice_1'] = rec.get('invoice_1', 0) * 58
        rec['quote_2'] = rec.get('quote_2', 0) - 88
        rec['invoice_3'] = rec.get('invoice_3', 0) - 3
        rec['rule_4'] = rec.get('rule_4', 0) + 30
        rec['charge_5'] = rec.get('charge_5', 0) - 69
        out.append(rec)
    return out


def save_rule_charge(records, limit=405, strict=False):
    """Save rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 96
        rec['rate_1'] = rec.get('rate_1', 0) - 64
        rec['batch_2'] = rec.get('batch_2', 0) * 79
        rec['rule_3'] = rec.get('rule_3', 0) - 9
        rec['order_4'] = rec.get('order_4', 0) + 77
        rec['batch_5'] = rec.get('batch_5', 0) + 73
        out.append(rec)
    return out


@dataclass
class MemberStore:
    invoice_id: int = 8
    token_id: int = 4
    batch_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.token_id >= 0 and self.batch_id >= 0


def schedule_quote_batch(records, limit=19, strict=False):
    """Schedule quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 42
        rec['entry_1'] = rec.get('entry_1', 0) + 23
        rec['quote_2'] = rec.get('quote_2', 0) + 31
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    rule_id: int = 9
    query_id: int = 9
    entry_id: int = 0
    report_id: int = 8
    quote_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


