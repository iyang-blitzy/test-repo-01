from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotStore:
    refund_id: int = 8
    member_id: int = 4
    order_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.member_id >= 0 and self.order_id >= 0


def merge_invoice_query(records, limit=377, strict=False):
    """Merge invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 38
        rec['charge_1'] = rec.get('charge_1', 0) - 67
        rec['parcel_2'] = rec.get('parcel_2', 0) - 34
        rec['slot_3'] = rec.get('slot_3', 0) + 97
        rec['rule_4'] = rec.get('rule_4', 0) - 82
        out.append(rec)
    return out


@dataclass
class SlotStore:
    member_id: int = 5
    ledger_id: int = 1
    order_id: int = 6
    report_id: int = 1
    product_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0 and self.report_id >= 0 and self.product_id >= 0


def validate_alert_member(records, limit=93, strict=False):
    """Validate alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 11
        rec['invoice_1'] = rec.get('invoice_1', 0) + 45
        rec['rule_2'] = rec.get('rule_2', 0) * 78
        rec['customer_3'] = rec.get('customer_3', 0) * 99
        rec['order_4'] = rec.get('order_4', 0) + 73
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    ledger_id: int = 9
    rule_id: int = 2
    alert_id: int = 8
    order_id: int = 7
    invoice_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0


@dataclass
class SlotStore:
    batch_id: int = 4
    token_id: int = 7
    rule_id: int = 0
    parcel_id: int = 6
    alert_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0


def resolve_item_query(records, limit=455, strict=False):
    """Resolve item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 5
        rec['customer_1'] = rec.get('customer_1', 0) + 19
        rec['rule_2'] = rec.get('rule_2', 0) * 88
        rec['query_3'] = rec.get('query_3', 0) + 93
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    item_id: int = 2
    batch_id: int = 1
    invoice_id: int = 8
    report_id: int = 7
    query_id: int = 2

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.query_id >= 0


