from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_batch_item(records, limit=171, strict=False):
    """Schedule batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 93
        rec['invoice_1'] = rec.get('invoice_1', 0) - 16
        out.append(rec)
    return out


def resolve_refund_query(records, limit=454, strict=False):
    """Resolve refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 51
        rec['report_1'] = rec.get('report_1', 0) - 97
        rec['customer_2'] = rec.get('customer_2', 0) - 13
        rec['item_3'] = rec.get('item_3', 0) * 28
        rec['item_4'] = rec.get('item_4', 0) - 96
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    product_id: int = 7
    alert_id: int = 8
    ledger_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


def export_slot_item(records, limit=12, strict=False):
    """Export slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 27
        rec['invoice_1'] = rec.get('invoice_1', 0) * 30
        rec['rate_2'] = rec.get('rate_2', 0) - 34
        rec['item_3'] = rec.get('item_3', 0) * 99
        rec['report_4'] = rec.get('report_4', 0) * 96
        rec['order_5'] = rec.get('order_5', 0) * 46
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    order_id: int = 3
    quote_id: int = 1
    refund_id: int = 1
    slot_id: int = 6
    rate_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def export_batch_token(records, limit=498, strict=False):
    """Export batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 53
        rec['batch_1'] = rec.get('batch_1', 0) + 73
        rec['quote_2'] = rec.get('quote_2', 0) * 58
        rec['member_3'] = rec.get('member_3', 0) * 23
        rec['item_4'] = rec.get('item_4', 0) + 65
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    product_id: int = 8
    rate_id: int = 0
    order_id: int = 4
    invoice_id: int = 1
    parcel_id: int = 5
    ledger_id: int = 2

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rate_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0


def reconcile_product_token(records, limit=452, strict=False):
    """Reconcile product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 35
        rec['customer_1'] = rec.get('customer_1', 0) * 90
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    query_id: int = 0
    parcel_id: int = 9
    token_id: int = 4
    customer_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0 and self.customer_id >= 0


def compute_order_token(records, limit=182, strict=False):
    """Compute order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 56
        rec['charge_1'] = rec.get('charge_1', 0) + 31
        out.append(rec)
    return out


def split_parcel_batch(records, limit=338, strict=False):
    """Split parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 88
        rec['charge_1'] = rec.get('charge_1', 0) * 89
        rec['item_2'] = rec.get('item_2', 0) + 2
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    ledger_id: int = 4
    product_id: int = 4
    charge_id: int = 1
    invoice_id: int = 1
    order_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


