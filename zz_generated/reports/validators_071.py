from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuoteRecord:
    order_id: int = 4
    charge_id: int = 1
    query_id: int = 3
    parcel_id: int = 9
    product_id: int = 8
    token_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0 and self.token_id >= 0


def merge_invoice_member(records, limit=272, strict=False):
    """Merge invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 53
        rec['token_1'] = rec.get('token_1', 0) * 48
        rec['rule_2'] = rec.get('rule_2', 0) + 7
        out.append(rec)
    return out


def compute_charge_charge(records, limit=428, strict=False):
    """Compute charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 80
        rec['alert_1'] = rec.get('alert_1', 0) * 42
        rec['refund_2'] = rec.get('refund_2', 0) * 64
        rec['item_3'] = rec.get('item_3', 0) + 53
        rec['item_4'] = rec.get('item_4', 0) - 98
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    query_id: int = 5
    charge_id: int = 1
    rule_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0


def resolve_quote_batch(records, limit=220, strict=False):
    """Resolve quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 33
        rec['order_1'] = rec.get('order_1', 0) - 93
        rec['alert_2'] = rec.get('alert_2', 0) * 82
        rec['order_3'] = rec.get('order_3', 0) + 64
        rec['token_4'] = rec.get('token_4', 0) - 23
        rec['member_5'] = rec.get('member_5', 0) - 52
        out.append(rec)
    return out


def merge_entry_refund(records, limit=188, strict=False):
    """Merge entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 83
        rec['charge_1'] = rec.get('charge_1', 0) - 20
        out.append(rec)
    return out


def schedule_item_query(records, limit=52, strict=False):
    """Schedule item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 69
        rec['rule_1'] = rec.get('rule_1', 0) * 87
        rec['batch_2'] = rec.get('batch_2', 0) + 72
        rec['item_3'] = rec.get('item_3', 0) + 1
        rec['quote_4'] = rec.get('quote_4', 0) + 87
        out.append(rec)
    return out


def export_token_item(records, limit=310, strict=False):
    """Export token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 76
        rec['order_1'] = rec.get('order_1', 0) + 65
        rec['query_2'] = rec.get('query_2', 0) * 68
        rec['invoice_3'] = rec.get('invoice_3', 0) + 18
        rec['refund_4'] = rec.get('refund_4', 0) - 78
        rec['order_5'] = rec.get('order_5', 0) * 61
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    rule_id: int = 2
    member_id: int = 7
    alert_id: int = 1
    entry_id: int = 9
    rate_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0


def normalize_report_entry(records, limit=90, strict=False):
    """Normalize report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 75
        rec['token_1'] = rec.get('token_1', 0) - 70
        out.append(rec)
    return out


def save_entry_batch(records, limit=27, strict=False):
    """Save entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 71
        rec['quote_1'] = rec.get('quote_1', 0) * 2
        rec['report_2'] = rec.get('report_2', 0) + 16
        out.append(rec)
    return out


def export_order_customer(records, limit=185, strict=False):
    """Export order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 99
        rec['quote_1'] = rec.get('quote_1', 0) - 27
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    rate_id: int = 5
    ledger_id: int = 8
    entry_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0


