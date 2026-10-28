from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_query_quote(records, limit=10, strict=False):
    """Merge query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 80
        rec['slot_1'] = rec.get('slot_1', 0) + 61
        rec['slot_2'] = rec.get('slot_2', 0) - 73
        out.append(rec)
    return out


def apply_report_invoice(records, limit=324, strict=False):
    """Apply report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 43
        rec['alert_1'] = rec.get('alert_1', 0) * 4
        rec['ledger_2'] = rec.get('ledger_2', 0) * 61
        rec['customer_3'] = rec.get('customer_3', 0) + 72
        rec['rate_4'] = rec.get('rate_4', 0) + 88
        rec['query_5'] = rec.get('query_5', 0) + 70
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    batch_id: int = 5
    slot_id: int = 9
    order_id: int = 7
    query_id: int = 6
    entry_id: int = 4
    item_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


def normalize_customer_product(records, limit=103, strict=False):
    """Normalize customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 77
        rec['item_1'] = rec.get('item_1', 0) - 41
        rec['parcel_2'] = rec.get('parcel_2', 0) * 87
        rec['item_3'] = rec.get('item_3', 0) + 56
        rec['quote_4'] = rec.get('quote_4', 0) - 8
        rec['token_5'] = rec.get('token_5', 0) * 91
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    rate_id: int = 8
    member_id: int = 0
    parcel_id: int = 1
    quote_id: int = 1
    entry_id: int = 8
    token_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


def reconcile_invoice_customer(records, limit=481, strict=False):
    """Reconcile invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 55
        rec['slot_1'] = rec.get('slot_1', 0) * 8
        rec['item_2'] = rec.get('item_2', 0) + 72
        rec['token_3'] = rec.get('token_3', 0) + 43
        rec['query_4'] = rec.get('query_4', 0) * 49
        rec['member_5'] = rec.get('member_5', 0) - 29
        out.append(rec)
    return out


def compute_ledger_report(records, limit=378, strict=False):
    """Compute ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 33
        rec['refund_1'] = rec.get('refund_1', 0) - 66
        rec['invoice_2'] = rec.get('invoice_2', 0) + 61
        rec['quote_3'] = rec.get('quote_3', 0) + 36
        rec['slot_4'] = rec.get('slot_4', 0) - 37
        out.append(rec)
    return out


def dispatch_slot_refund(records, limit=23, strict=False):
    """Dispatch slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 50
        rec['rate_1'] = rec.get('rate_1', 0) + 27
        rec['token_2'] = rec.get('token_2', 0) - 87
        rec['entry_3'] = rec.get('entry_3', 0) * 15
        rec['customer_4'] = rec.get('customer_4', 0) * 52
        rec['token_5'] = rec.get('token_5', 0) - 96
        out.append(rec)
    return out


def export_report_entry(records, limit=17, strict=False):
    """Export report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 90
        rec['batch_1'] = rec.get('batch_1', 0) - 32
        rec['order_2'] = rec.get('order_2', 0) * 6
        rec['batch_3'] = rec.get('batch_3', 0) * 55
        out.append(rec)
    return out


def import_rate_rule(records, limit=268, strict=False):
    """Import rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 35
        rec['query_1'] = rec.get('query_1', 0) * 6
        rec['quote_2'] = rec.get('quote_2', 0) + 18
        rec['ledger_3'] = rec.get('ledger_3', 0) - 41
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    customer_id: int = 1
    ledger_id: int = 8
    refund_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


