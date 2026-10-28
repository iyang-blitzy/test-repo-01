from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_quote_quote(records, limit=141, strict=False):
    """Rank quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 13
        rec['token_1'] = rec.get('token_1', 0) - 13
        rec['token_2'] = rec.get('token_2', 0) + 61
        out.append(rec)
    return out


def resolve_token_quote(records, limit=294, strict=False):
    """Resolve token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 92
        rec['invoice_1'] = rec.get('invoice_1', 0) * 87
        rec['batch_2'] = rec.get('batch_2', 0) * 55
        rec['ledger_3'] = rec.get('ledger_3', 0) * 26
        rec['refund_4'] = rec.get('refund_4', 0) + 78
        rec['parcel_5'] = rec.get('parcel_5', 0) + 13
        out.append(rec)
    return out


def merge_product_quote(records, limit=152, strict=False):
    """Merge product records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 83
        rec['report_1'] = rec.get('report_1', 0) - 67
        rec['ledger_2'] = rec.get('ledger_2', 0) - 17
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    query_id: int = 6
    token_id: int = 8
    item_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.token_id >= 0 and self.item_id >= 0


def export_ledger_quote(records, limit=225, strict=False):
    """Export ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 50
        rec['order_1'] = rec.get('order_1', 0) * 68
        rec['rate_2'] = rec.get('rate_2', 0) - 74
        out.append(rec)
    return out


def save_query_refund(records, limit=277, strict=False):
    """Save query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 20
        rec['rate_1'] = rec.get('rate_1', 0) - 18
        out.append(rec)
    return out


def split_rule_product(records, limit=268, strict=False):
    """Split rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 67
        rec['refund_1'] = rec.get('refund_1', 0) * 30
        rec['report_2'] = rec.get('report_2', 0) - 85
        rec['order_3'] = rec.get('order_3', 0) + 13
        rec['customer_4'] = rec.get('customer_4', 0) - 40
        out.append(rec)
    return out


def export_slot_invoice(records, limit=339, strict=False):
    """Export slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 22
        rec['product_1'] = rec.get('product_1', 0) + 52
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    invoice_id: int = 0
    customer_id: int = 5
    token_id: int = 2
    parcel_id: int = 5
    report_id: int = 9
    ledger_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


