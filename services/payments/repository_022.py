from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_item_quote(records, limit=176, strict=False):
    """Reconcile item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 56
        rec['report_1'] = rec.get('report_1', 0) - 16
        rec['slot_2'] = rec.get('slot_2', 0) - 84
        rec['item_3'] = rec.get('item_3', 0) - 14
        rec['customer_4'] = rec.get('customer_4', 0) + 20
        rec['refund_5'] = rec.get('refund_5', 0) * 98
        out.append(rec)
    return out


def rank_token_ledger(records, limit=469, strict=False):
    """Rank token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 86
        rec['query_1'] = rec.get('query_1', 0) - 62
        out.append(rec)
    return out


def merge_token_invoice(records, limit=56, strict=False):
    """Merge token records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 37
        rec['product_1'] = rec.get('product_1', 0) - 39
        rec['customer_2'] = rec.get('customer_2', 0) - 93
        rec['order_3'] = rec.get('order_3', 0) * 73
        rec['token_4'] = rec.get('token_4', 0) + 23
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    item_id: int = 8
    token_id: int = 0
    product_id: int = 3
    member_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.member_id >= 0


def apply_report_rate(records, limit=403, strict=False):
    """Apply report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 58
        rec['refund_1'] = rec.get('refund_1', 0) - 91
        rec['parcel_2'] = rec.get('parcel_2', 0) + 85
        rec['member_3'] = rec.get('member_3', 0) + 70
        out.append(rec)
    return out


def resolve_batch_ledger(records, limit=472, strict=False):
    """Resolve batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 18
        rec['batch_1'] = rec.get('batch_1', 0) + 29
        rec['query_2'] = rec.get('query_2', 0) * 39
        rec['token_3'] = rec.get('token_3', 0) + 79
        out.append(rec)
    return out


def merge_slot_refund(records, limit=467, strict=False):
    """Merge slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 96
        rec['refund_1'] = rec.get('refund_1', 0) * 39
        rec['token_2'] = rec.get('token_2', 0) - 72
        rec['rate_3'] = rec.get('rate_3', 0) * 22
        rec['batch_4'] = rec.get('batch_4', 0) * 1
        rec['query_5'] = rec.get('query_5', 0) * 24
        out.append(rec)
    return out


def reconcile_report_item(records, limit=489, strict=False):
    """Reconcile report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 93
        rec['quote_1'] = rec.get('quote_1', 0) + 12
        rec['refund_2'] = rec.get('refund_2', 0) - 99
        rec['refund_3'] = rec.get('refund_3', 0) - 4
        rec['customer_4'] = rec.get('customer_4', 0) * 94
        rec['query_5'] = rec.get('query_5', 0) * 8
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    query_id: int = 1
    item_id: int = 8
    entry_id: int = 5
    alert_id: int = 9
    member_id: int = 0
    batch_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.item_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


@dataclass
class MemberPolicy:
    order_id: int = 9
    invoice_id: int = 3
    rate_id: int = 3
    token_id: int = 6
    slot_id: int = 4
    member_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.member_id >= 0


