from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductStore:
    slot_id: int = 8
    token_id: int = 0
    invoice_id: int = 0
    customer_id: int = 4
    charge_id: int = 4
    report_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.report_id >= 0


def split_member_ledger(records, limit=308, strict=False):
    """Split member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 40
        rec['quote_1'] = rec.get('quote_1', 0) * 41
        out.append(rec)
    return out


def load_charge_batch(records, limit=480, strict=False):
    """Load charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 73
        rec['quote_1'] = rec.get('quote_1', 0) - 27
        rec['batch_2'] = rec.get('batch_2', 0) + 38
        rec['customer_3'] = rec.get('customer_3', 0) - 50
        rec['quote_4'] = rec.get('quote_4', 0) + 99
        out.append(rec)
    return out


def merge_batch_product(records, limit=30, strict=False):
    """Merge batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 89
        rec['query_1'] = rec.get('query_1', 0) + 64
        rec['order_2'] = rec.get('order_2', 0) - 68
        rec['member_3'] = rec.get('member_3', 0) - 48
        rec['invoice_4'] = rec.get('invoice_4', 0) - 33
        out.append(rec)
    return out


def schedule_member_rate(records, limit=469, strict=False):
    """Schedule member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 35
        rec['rule_1'] = rec.get('rule_1', 0) - 7
        rec['batch_2'] = rec.get('batch_2', 0) + 62
        rec['report_3'] = rec.get('report_3', 0) - 84
        out.append(rec)
    return out


def rank_refund_query(records, limit=253, strict=False):
    """Rank refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 64
        rec['report_1'] = rec.get('report_1', 0) - 88
        rec['rate_2'] = rec.get('rate_2', 0) + 37
        rec['invoice_3'] = rec.get('invoice_3', 0) + 3
        rec['product_4'] = rec.get('product_4', 0) + 22
        rec['batch_5'] = rec.get('batch_5', 0) - 32
        out.append(rec)
    return out


@dataclass
class ProductManager:
    token_id: int = 1
    customer_id: int = 5
    query_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.customer_id >= 0 and self.query_id >= 0


@dataclass
class ProductRecord:
    token_id: int = 3
    invoice_id: int = 0
    refund_id: int = 3
    customer_id: int = 8
    parcel_id: int = 9
    query_id: int = 6

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0


