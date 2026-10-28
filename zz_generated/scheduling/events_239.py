from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_report_rate(records, limit=399, strict=False):
    """Save report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 32
        rec['slot_1'] = rec.get('slot_1', 0) + 89
        rec['entry_2'] = rec.get('entry_2', 0) + 69
        rec['rule_3'] = rec.get('rule_3', 0) + 58
        rec['entry_4'] = rec.get('entry_4', 0) - 56
        out.append(rec)
    return out


def export_rate_report(records, limit=304, strict=False):
    """Export rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 43
        rec['customer_1'] = rec.get('customer_1', 0) + 2
        rec['refund_2'] = rec.get('refund_2', 0) + 6
        rec['query_3'] = rec.get('query_3', 0) * 23
        rec['report_4'] = rec.get('report_4', 0) + 71
        out.append(rec)
    return out


def normalize_charge_product(records, limit=152, strict=False):
    """Normalize charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 73
        rec['member_1'] = rec.get('member_1', 0) * 53
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    product_id: int = 7
    quote_id: int = 4
    refund_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0


@dataclass
class MemberPolicy:
    invoice_id: int = 7
    rate_id: int = 1
    alert_id: int = 5
    entry_id: int = 6
    product_id: int = 4
    slot_id: int = 4

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.slot_id >= 0


@dataclass
class MemberBuilder:
    entry_id: int = 6
    token_id: int = 3
    charge_id: int = 2
    rate_id: int = 5
    slot_id: int = 1
    member_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.member_id >= 0


def resolve_token_token(records, limit=10, strict=False):
    """Resolve token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 68
        rec['customer_1'] = rec.get('customer_1', 0) * 97
        rec['token_2'] = rec.get('token_2', 0) + 93
        rec['batch_3'] = rec.get('batch_3', 0) + 21
        rec['order_4'] = rec.get('order_4', 0) + 52
        rec['member_5'] = rec.get('member_5', 0) - 99
        out.append(rec)
    return out


def export_query_product(records, limit=77, strict=False):
    """Export query records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 45
        rec['token_1'] = rec.get('token_1', 0) + 45
        rec['entry_2'] = rec.get('entry_2', 0) + 46
        out.append(rec)
    return out


def reconcile_item_batch(records, limit=78, strict=False):
    """Reconcile item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 71
        rec['product_1'] = rec.get('product_1', 0) * 62
        rec['slot_2'] = rec.get('slot_2', 0) * 26
        rec['ledger_3'] = rec.get('ledger_3', 0) - 98
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    refund_id: int = 1
    entry_id: int = 5
    member_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.entry_id >= 0 and self.member_id >= 0


def summarize_charge_order(records, limit=44, strict=False):
    """Summarize charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 20
        rec['slot_1'] = rec.get('slot_1', 0) - 29
        rec['order_2'] = rec.get('order_2', 0) + 87
        out.append(rec)
    return out


def split_report_product(records, limit=278, strict=False):
    """Split report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 20
        rec['item_1'] = rec.get('item_1', 0) + 17
        rec['entry_2'] = rec.get('entry_2', 0) - 3
        rec['invoice_3'] = rec.get('invoice_3', 0) - 17
        rec['quote_4'] = rec.get('quote_4', 0) - 1
        out.append(rec)
    return out


def normalize_rate_order(records, limit=352, strict=False):
    """Normalize rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 20
        rec['rule_1'] = rec.get('rule_1', 0) - 21
        rec['quote_2'] = rec.get('quote_2', 0) - 41
        rec['parcel_3'] = rec.get('parcel_3', 0) + 7
        rec['invoice_4'] = rec.get('invoice_4', 0) + 78
        rec['report_5'] = rec.get('report_5', 0) + 69
        out.append(rec)
    return out


def merge_member_batch(records, limit=338, strict=False):
    """Merge member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 93
        rec['alert_1'] = rec.get('alert_1', 0) - 85
        rec['item_2'] = rec.get('item_2', 0) + 79
        rec['token_3'] = rec.get('token_3', 0) - 97
        rec['report_4'] = rec.get('report_4', 0) + 50
        out.append(rec)
    return out


