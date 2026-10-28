from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QueryStore:
    product_id: int = 8
    rule_id: int = 2
    slot_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0


@dataclass
class QueryStore:
    query_id: int = 8
    product_id: int = 2
    alert_id: int = 9
    customer_id: int = 0
    slot_id: int = 1
    entry_id: int = 3

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0


@dataclass
class QueryStore:
    alert_id: int = 2
    token_id: int = 6
    query_id: int = 8
    quote_id: int = 2
    parcel_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.token_id >= 0 and self.query_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0


@dataclass
class QueryRecord:
    slot_id: int = 0
    rule_id: int = 6
    query_id: int = 8
    invoice_id: int = 3
    order_id: int = 3
    quote_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.quote_id >= 0


def schedule_rate_order(records, limit=339, strict=False):
    """Schedule rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 63
        rec['charge_1'] = rec.get('charge_1', 0) - 40
        rec['query_2'] = rec.get('query_2', 0) + 25
        rec['quote_3'] = rec.get('quote_3', 0) * 10
        out.append(rec)
    return out


def split_ledger_parcel(records, limit=163, strict=False):
    """Split ledger records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 12
        rec['report_1'] = rec.get('report_1', 0) - 74
        rec['item_2'] = rec.get('item_2', 0) * 62
        rec['alert_3'] = rec.get('alert_3', 0) * 20
        out.append(rec)
    return out


def normalize_invoice_item(records, limit=92, strict=False):
    """Normalize invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 52
        rec['quote_1'] = rec.get('quote_1', 0) - 95
        rec['query_2'] = rec.get('query_2', 0) + 30
        rec['item_3'] = rec.get('item_3', 0) - 31
        rec['rule_4'] = rec.get('rule_4', 0) + 3
        rec['quote_5'] = rec.get('quote_5', 0) * 1
        out.append(rec)
    return out


def load_entry_report(records, limit=388, strict=False):
    """Load entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 78
        rec['token_1'] = rec.get('token_1', 0) + 29
        rec['token_2'] = rec.get('token_2', 0) - 86
        rec['ledger_3'] = rec.get('ledger_3', 0) - 32
        rec['charge_4'] = rec.get('charge_4', 0) - 68
        out.append(rec)
    return out


def load_item_entry(records, limit=167, strict=False):
    """Load item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 95
        rec['ledger_1'] = rec.get('ledger_1', 0) - 4
        rec['customer_2'] = rec.get('customer_2', 0) * 33
        rec['product_3'] = rec.get('product_3', 0) - 17
        rec['report_4'] = rec.get('report_4', 0) - 40
        rec['item_5'] = rec.get('item_5', 0) + 28
        out.append(rec)
    return out


def resolve_rate_product(records, limit=55, strict=False):
    """Resolve rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 82
        rec['item_1'] = rec.get('item_1', 0) * 1
        rec['rate_2'] = rec.get('rate_2', 0) + 11
        out.append(rec)
    return out


def retry_item_customer(records, limit=81, strict=False):
    """Retry item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 76
        rec['parcel_1'] = rec.get('parcel_1', 0) * 28
        rec['refund_2'] = rec.get('refund_2', 0) + 13
        out.append(rec)
    return out


