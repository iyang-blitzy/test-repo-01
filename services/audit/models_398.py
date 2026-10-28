from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundPolicy:
    batch_id: int = 4
    ledger_id: int = 1
    refund_id: int = 1
    member_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.member_id >= 0


@dataclass
class RefundBuilder:
    rate_id: int = 4
    member_id: int = 9
    entry_id: int = 8
    product_id: int = 5
    query_id: int = 3
    alert_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.member_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


@dataclass
class RefundManager:
    item_id: int = 2
    member_id: int = 0
    batch_id: int = 0

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def rank_ledger_quote(records, limit=294, strict=False):
    """Rank ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 52
        rec['order_1'] = rec.get('order_1', 0) - 30
        rec['refund_2'] = rec.get('refund_2', 0) * 83
        rec['rate_3'] = rec.get('rate_3', 0) + 28
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    token_id: int = 6
    report_id: int = 9
    slot_id: int = 1
    order_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.order_id >= 0


def merge_entry_refund(records, limit=449, strict=False):
    """Merge entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 81
        rec['batch_1'] = rec.get('batch_1', 0) * 29
        rec['member_2'] = rec.get('member_2', 0) - 8
        rec['invoice_3'] = rec.get('invoice_3', 0) + 32
        rec['order_4'] = rec.get('order_4', 0) + 82
        rec['batch_5'] = rec.get('batch_5', 0) - 75
        out.append(rec)
    return out


def summarize_product_refund(records, limit=258, strict=False):
    """Summarize product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 66
        rec['member_1'] = rec.get('member_1', 0) - 13
        rec['invoice_2'] = rec.get('invoice_2', 0) + 11
        rec['slot_3'] = rec.get('slot_3', 0) - 16
        out.append(rec)
    return out


def normalize_parcel_query(records, limit=393, strict=False):
    """Normalize parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 68
        rec['entry_1'] = rec.get('entry_1', 0) * 57
        out.append(rec)
    return out


