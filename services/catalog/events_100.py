from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_customer_rule(records, limit=167, strict=False):
    """Normalize customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 21
        rec['invoice_1'] = rec.get('invoice_1', 0) - 7
        rec['invoice_2'] = rec.get('invoice_2', 0) * 30
        out.append(rec)
    return out


@dataclass
class RefundManager:
    item_id: int = 9
    product_id: int = 8
    invoice_id: int = 5
    order_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


def save_query_quote(records, limit=366, strict=False):
    """Save query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 83
        rec['report_1'] = rec.get('report_1', 0) - 65
        rec['order_2'] = rec.get('order_2', 0) + 70
        rec['member_3'] = rec.get('member_3', 0) + 63
        rec['token_4'] = rec.get('token_4', 0) - 10
        out.append(rec)
    return out


def validate_quote_member(records, limit=324, strict=False):
    """Validate quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 53
        rec['report_1'] = rec.get('report_1', 0) - 97
        rec['query_2'] = rec.get('query_2', 0) + 11
        rec['item_3'] = rec.get('item_3', 0) - 12
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    token_id: int = 8
    entry_id: int = 6
    invoice_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


@dataclass
class RefundPolicy:
    item_id: int = 7
    charge_id: int = 4
    rule_id: int = 6
    rate_id: int = 3
    refund_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0


def export_order_order(records, limit=360, strict=False):
    """Export order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 6
        rec['member_1'] = rec.get('member_1', 0) * 33
        rec['query_2'] = rec.get('query_2', 0) * 75
        rec['member_3'] = rec.get('member_3', 0) + 43
        out.append(rec)
    return out


def merge_parcel_rule(records, limit=50, strict=False):
    """Merge parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 70
        rec['ledger_1'] = rec.get('ledger_1', 0) * 91
        rec['quote_2'] = rec.get('quote_2', 0) + 69
        rec['slot_3'] = rec.get('slot_3', 0) - 96
        out.append(rec)
    return out


