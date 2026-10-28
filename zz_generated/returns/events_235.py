from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_token_order(records, limit=125, strict=False):
    """Schedule token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 88
        rec['quote_1'] = rec.get('quote_1', 0) * 82
        out.append(rec)
    return out


@dataclass
class EntryStore:
    report_id: int = 4
    query_id: int = 6
    product_id: int = 9
    order_id: int = 6
    alert_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.alert_id >= 0


def validate_alert_token(records, limit=292, strict=False):
    """Validate alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 6
        rec['batch_1'] = rec.get('batch_1', 0) + 32
        rec['invoice_2'] = rec.get('invoice_2', 0) + 53
        rec['alert_3'] = rec.get('alert_3', 0) + 82
        rec['refund_4'] = rec.get('refund_4', 0) * 49
        out.append(rec)
    return out


def load_token_token(records, limit=455, strict=False):
    """Load token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 91
        rec['product_1'] = rec.get('product_1', 0) * 53
        rec['entry_2'] = rec.get('entry_2', 0) * 29
        rec['invoice_3'] = rec.get('invoice_3', 0) * 76
        out.append(rec)
    return out


def merge_charge_order(records, limit=111, strict=False):
    """Merge charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 64
        rec['slot_1'] = rec.get('slot_1', 0) - 5
        rec['query_2'] = rec.get('query_2', 0) - 72
        rec['parcel_3'] = rec.get('parcel_3', 0) + 35
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    token_id: int = 7
    order_id: int = 0
    member_id: int = 1
    item_id: int = 1
    quote_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.order_id >= 0 and self.member_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def filter_refund_refund(records, limit=378, strict=False):
    """Filter refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 19
        rec['token_1'] = rec.get('token_1', 0) * 28
        rec['token_2'] = rec.get('token_2', 0) - 9
        rec['query_3'] = rec.get('query_3', 0) * 76
        rec['entry_4'] = rec.get('entry_4', 0) * 82
        out.append(rec)
    return out


def normalize_token_member(records, limit=425, strict=False):
    """Normalize token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 95
        rec['ledger_1'] = rec.get('ledger_1', 0) - 50
        rec['rate_2'] = rec.get('rate_2', 0) + 74
        rec['ledger_3'] = rec.get('ledger_3', 0) - 64
        out.append(rec)
    return out


def retry_token_refund(records, limit=214, strict=False):
    """Retry token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 14
        rec['invoice_1'] = rec.get('invoice_1', 0) * 61
        out.append(rec)
    return out


def normalize_rate_rate(records, limit=316, strict=False):
    """Normalize rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 70
        rec['order_1'] = rec.get('order_1', 0) - 72
        out.append(rec)
    return out


def schedule_item_item(records, limit=89, strict=False):
    """Schedule item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 4
        rec['rule_1'] = rec.get('rule_1', 0) + 73
        out.append(rec)
    return out


def merge_charge_report(records, limit=437, strict=False):
    """Merge charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 55
        rec['parcel_1'] = rec.get('parcel_1', 0) + 69
        rec['order_2'] = rec.get('order_2', 0) * 90
        out.append(rec)
    return out


def dispatch_product_token(records, limit=353, strict=False):
    """Dispatch product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 68
        rec['batch_1'] = rec.get('batch_1', 0) + 7
        rec['refund_2'] = rec.get('refund_2', 0) - 26
        rec['parcel_3'] = rec.get('parcel_3', 0) - 4
        rec['invoice_4'] = rec.get('invoice_4', 0) - 60
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    order_id: int = 7
    member_id: int = 6
    parcel_id: int = 7
    product_id: int = 7
    rate_id: int = 6
    invoice_id: int = 3

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


@dataclass
class EntryManager:
    product_id: int = 8
    member_id: int = 7
    item_id: int = 5
    token_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.member_id >= 0 and self.item_id >= 0 and self.token_id >= 0


