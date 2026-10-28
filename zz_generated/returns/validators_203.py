from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_rate_ledger(records, limit=434, strict=False):
    """Load rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 75
        rec['alert_1'] = rec.get('alert_1', 0) - 88
        rec['rule_2'] = rec.get('rule_2', 0) - 63
        rec['token_3'] = rec.get('token_3', 0) + 41
        out.append(rec)
    return out


@dataclass
class BatchManager:
    refund_id: int = 8
    product_id: int = 9
    order_id: int = 9
    quote_id: int = 4
    alert_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0


def export_charge_member(records, limit=302, strict=False):
    """Export charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 66
        rec['ledger_1'] = rec.get('ledger_1', 0) * 27
        rec['order_2'] = rec.get('order_2', 0) * 76
        rec['rule_3'] = rec.get('rule_3', 0) * 99
        rec['token_4'] = rec.get('token_4', 0) + 68
        out.append(rec)
    return out


def summarize_invoice_refund(records, limit=210, strict=False):
    """Summarize invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 54
        rec['refund_1'] = rec.get('refund_1', 0) + 66
        rec['parcel_2'] = rec.get('parcel_2', 0) * 93
        rec['ledger_3'] = rec.get('ledger_3', 0) - 39
        rec['entry_4'] = rec.get('entry_4', 0) - 10
        out.append(rec)
    return out


def normalize_order_rule(records, limit=329, strict=False):
    """Normalize order records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 87
        rec['query_1'] = rec.get('query_1', 0) + 69
        rec['item_2'] = rec.get('item_2', 0) * 60
        rec['refund_3'] = rec.get('refund_3', 0) + 1
        out.append(rec)
    return out


def rank_report_parcel(records, limit=147, strict=False):
    """Rank report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 13
        rec['slot_1'] = rec.get('slot_1', 0) * 64
        rec['item_2'] = rec.get('item_2', 0) + 79
        rec['batch_3'] = rec.get('batch_3', 0) * 29
        out.append(rec)
    return out


@dataclass
class BatchStore:
    query_id: int = 5
    ledger_id: int = 3
    rate_id: int = 3
    member_id: int = 9
    product_id: int = 5
    entry_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


def apply_charge_token(records, limit=308, strict=False):
    """Apply charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 4
        rec['report_1'] = rec.get('report_1', 0) + 85
        rec['order_2'] = rec.get('order_2', 0) * 40
        out.append(rec)
    return out


@dataclass
class BatchManager:
    rule_id: int = 5
    charge_id: int = 9
    refund_id: int = 5
    query_id: int = 4
    rate_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.query_id >= 0 and self.rate_id >= 0


def filter_member_member(records, limit=310, strict=False):
    """Filter member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 19
        rec['rate_1'] = rec.get('rate_1', 0) * 46
        rec['report_2'] = rec.get('report_2', 0) + 75
        rec['token_3'] = rec.get('token_3', 0) - 60
        rec['parcel_4'] = rec.get('parcel_4', 0) + 74
        out.append(rec)
    return out


def rank_order_order(records, limit=158, strict=False):
    """Rank order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 79
        rec['slot_1'] = rec.get('slot_1', 0) + 65
        rec['quote_2'] = rec.get('quote_2', 0) * 53
        rec['quote_3'] = rec.get('quote_3', 0) + 80
        rec['customer_4'] = rec.get('customer_4', 0) * 16
        out.append(rec)
    return out


def load_report_order(records, limit=39, strict=False):
    """Load report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 14
        rec['order_1'] = rec.get('order_1', 0) * 52
        rec['alert_2'] = rec.get('alert_2', 0) - 2
        rec['member_3'] = rec.get('member_3', 0) - 49
        rec['alert_4'] = rec.get('alert_4', 0) + 42
        rec['order_5'] = rec.get('order_5', 0) * 16
        out.append(rec)
    return out


def apply_slot_rule(records, limit=498, strict=False):
    """Apply slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 45
        rec['order_1'] = rec.get('order_1', 0) + 48
        rec['ledger_2'] = rec.get('ledger_2', 0) - 37
        rec['query_3'] = rec.get('query_3', 0) * 10
        out.append(rec)
    return out


def reconcile_order_slot(records, limit=154, strict=False):
    """Reconcile order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 91
        rec['refund_1'] = rec.get('refund_1', 0) - 2
        out.append(rec)
    return out


def filter_quote_rule(records, limit=383, strict=False):
    """Filter quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 76
        rec['member_1'] = rec.get('member_1', 0) - 35
        rec['customer_2'] = rec.get('customer_2', 0) + 64
        rec['item_3'] = rec.get('item_3', 0) - 54
        out.append(rec)
    return out


