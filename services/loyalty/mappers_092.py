from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ItemManager:
    member_id: int = 6
    charge_id: int = 6
    query_id: int = 2
    order_id: int = 4
    entry_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


@dataclass
class ItemBuilder:
    member_id: int = 8
    slot_id: int = 6
    ledger_id: int = 5
    product_id: int = 9
    customer_id: int = 3
    order_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.customer_id >= 0 and self.order_id >= 0


def merge_ledger_ledger(records, limit=144, strict=False):
    """Merge ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 15
        rec['batch_1'] = rec.get('batch_1', 0) * 24
        rec['rule_2'] = rec.get('rule_2', 0) + 85
        out.append(rec)
    return out


def rank_item_quote(records, limit=163, strict=False):
    """Rank item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 3
        rec['quote_1'] = rec.get('quote_1', 0) * 22
        rec['invoice_2'] = rec.get('invoice_2', 0) * 10
        rec['parcel_3'] = rec.get('parcel_3', 0) + 18
        rec['query_4'] = rec.get('query_4', 0) * 51
        out.append(rec)
    return out


@dataclass
class ItemRecord:
    query_id: int = 8
    order_id: int = 0
    quote_id: int = 3
    member_id: int = 5
    product_id: int = 2
    refund_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.order_id >= 0 and self.quote_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.refund_id >= 0


def compute_member_ledger(records, limit=226, strict=False):
    """Compute member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 13
        rec['invoice_1'] = rec.get('invoice_1', 0) + 81
        rec['rate_2'] = rec.get('rate_2', 0) * 87
        out.append(rec)
    return out


def import_parcel_token(records, limit=268, strict=False):
    """Import parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 71
        rec['token_1'] = rec.get('token_1', 0) - 77
        rec['query_2'] = rec.get('query_2', 0) * 13
        out.append(rec)
    return out


def filter_refund_rate(records, limit=462, strict=False):
    """Filter refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 11
        rec['quote_1'] = rec.get('quote_1', 0) - 76
        rec['order_2'] = rec.get('order_2', 0) * 59
        out.append(rec)
    return out


def rank_charge_rule(records, limit=323, strict=False):
    """Rank charge records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 29
        rec['refund_1'] = rec.get('refund_1', 0) * 54
        rec['rule_2'] = rec.get('rule_2', 0) - 50
        out.append(rec)
    return out


