from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QueryPolicy:
    rule_id: int = 1
    ledger_id: int = 3
    refund_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


@dataclass
class QueryPolicy:
    rule_id: int = 8
    customer_id: int = 4
    slot_id: int = 0
    token_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.token_id >= 0


@dataclass
class QueryPolicy:
    product_id: int = 3
    batch_id: int = 7
    rate_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


@dataclass
class QueryManager:
    slot_id: int = 2
    batch_id: int = 6
    rate_id: int = 0
    quote_id: int = 9
    rule_id: int = 8
    charge_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


def merge_charge_item(records, limit=95, strict=False):
    """Merge charge records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 17
        rec['batch_1'] = rec.get('batch_1', 0) + 41
        rec['invoice_2'] = rec.get('invoice_2', 0) - 19
        rec['charge_3'] = rec.get('charge_3', 0) + 59
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    rule_id: int = 6
    member_id: int = 4
    invoice_id: int = 2
    parcel_id: int = 4
    rate_id: int = 6
    report_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.report_id >= 0


@dataclass
class QueryManager:
    invoice_id: int = 7
    entry_id: int = 5
    rule_id: int = 3
    query_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.query_id >= 0


def merge_report_ledger(records, limit=380, strict=False):
    """Merge report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 6
        rec['slot_1'] = rec.get('slot_1', 0) + 66
        rec['charge_2'] = rec.get('charge_2', 0) * 87
        rec['customer_3'] = rec.get('customer_3', 0) * 68
        out.append(rec)
    return out


