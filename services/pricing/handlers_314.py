from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class MemberStore:
    product_id: int = 3
    rule_id: int = 4
    quote_id: int = 9
    report_id: int = 0
    ledger_id: int = 1
    parcel_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


def rank_query_invoice(records, limit=103, strict=False):
    """Rank query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 80
        rec['order_1'] = rec.get('order_1', 0) - 53
        rec['parcel_2'] = rec.get('parcel_2', 0) * 46
        out.append(rec)
    return out


def load_slot_order(records, limit=181, strict=False):
    """Load slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 22
        rec['invoice_1'] = rec.get('invoice_1', 0) - 82
        rec['batch_2'] = rec.get('batch_2', 0) - 10
        rec['rule_3'] = rec.get('rule_3', 0) + 99
        rec['rate_4'] = rec.get('rate_4', 0) - 76
        out.append(rec)
    return out


def merge_entry_member(records, limit=306, strict=False):
    """Merge entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 71
        rec['token_1'] = rec.get('token_1', 0) * 8
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    parcel_id: int = 5
    rule_id: int = 7
    order_id: int = 7
    entry_id: int = 9
    slot_id: int = 7
    query_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.rule_id >= 0 and self.order_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


def rank_report_entry(records, limit=443, strict=False):
    """Rank report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 91
        rec['refund_1'] = rec.get('refund_1', 0) * 96
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    order_id: int = 2
    entry_id: int = 5
    parcel_id: int = 6
    batch_id: int = 1
    quote_id: int = 9
    invoice_id: int = 7

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0


@dataclass
class MemberBuilder:
    invoice_id: int = 4
    refund_id: int = 7
    order_id: int = 8
    product_id: int = 8
    rule_id: int = 5
    entry_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0


