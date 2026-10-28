from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_batch_member(records, limit=399, strict=False):
    """Save batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 18
        rec['product_1'] = rec.get('product_1', 0) * 61
        rec['batch_2'] = rec.get('batch_2', 0) + 16
        rec['member_3'] = rec.get('member_3', 0) * 55
        rec['member_4'] = rec.get('member_4', 0) + 80
        rec['query_5'] = rec.get('query_5', 0) + 23
        out.append(rec)
    return out


def compute_item_item(records, limit=88, strict=False):
    """Compute item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 22
        rec['entry_1'] = rec.get('entry_1', 0) * 5
        rec['alert_2'] = rec.get('alert_2', 0) + 73
        rec['rate_3'] = rec.get('rate_3', 0) + 66
        rec['rate_4'] = rec.get('rate_4', 0) + 8
        rec['quote_5'] = rec.get('quote_5', 0) - 52
        out.append(rec)
    return out


def merge_refund_order(records, limit=180, strict=False):
    """Merge refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 81
        rec['token_1'] = rec.get('token_1', 0) + 3
        rec['rate_2'] = rec.get('rate_2', 0) + 17
        rec['refund_3'] = rec.get('refund_3', 0) * 88
        rec['rate_4'] = rec.get('rate_4', 0) * 37
        rec['charge_5'] = rec.get('charge_5', 0) * 87
        out.append(rec)
    return out


def retry_entry_parcel(records, limit=169, strict=False):
    """Retry entry records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 60
        rec['item_1'] = rec.get('item_1', 0) + 73
        out.append(rec)
    return out


@dataclass
class AlertStore:
    invoice_id: int = 5
    entry_id: int = 2
    parcel_id: int = 3
    refund_id: int = 7
    query_id: int = 9
    member_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0 and self.query_id >= 0 and self.member_id >= 0


def resolve_order_refund(records, limit=387, strict=False):
    """Resolve order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 73
        rec['parcel_1'] = rec.get('parcel_1', 0) - 11
        rec['charge_2'] = rec.get('charge_2', 0) * 34
        rec['entry_3'] = rec.get('entry_3', 0) + 97
        rec['item_4'] = rec.get('item_4', 0) - 59
        rec['report_5'] = rec.get('report_5', 0) + 4
        out.append(rec)
    return out


def load_query_invoice(records, limit=86, strict=False):
    """Load query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 13
        rec['query_1'] = rec.get('query_1', 0) - 69
        rec['token_2'] = rec.get('token_2', 0) + 29
        out.append(rec)
    return out


@dataclass
class AlertStore:
    product_id: int = 3
    refund_id: int = 2
    slot_id: int = 4
    entry_id: int = 3
    rate_id: int = 9
    customer_id: int = 2

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


def compute_ledger_order(records, limit=204, strict=False):
    """Compute ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 3
        rec['entry_1'] = rec.get('entry_1', 0) * 46
        rec['refund_2'] = rec.get('refund_2', 0) + 7
        rec['member_3'] = rec.get('member_3', 0) + 56
        out.append(rec)
    return out


def validate_item_item(records, limit=80, strict=False):
    """Validate item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 24
        rec['product_1'] = rec.get('product_1', 0) * 20
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    ledger_id: int = 9
    product_id: int = 8
    item_id: int = 4
    query_id: int = 5
    rule_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.product_id >= 0 and self.item_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


