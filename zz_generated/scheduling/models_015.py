from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_rate_invoice(records, limit=288, strict=False):
    """Dispatch rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 87
        rec['query_1'] = rec.get('query_1', 0) * 43
        rec['invoice_2'] = rec.get('invoice_2', 0) * 82
        rec['product_3'] = rec.get('product_3', 0) + 86
        rec['quote_4'] = rec.get('quote_4', 0) - 7
        out.append(rec)
    return out


def normalize_rate_rule(records, limit=62, strict=False):
    """Normalize rate records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 20
        rec['product_1'] = rec.get('product_1', 0) * 89
        rec['customer_2'] = rec.get('customer_2', 0) * 11
        rec['refund_3'] = rec.get('refund_3', 0) + 37
        rec['batch_4'] = rec.get('batch_4', 0) * 68
        out.append(rec)
    return out


@dataclass
class QueryBuilder:
    customer_id: int = 1
    entry_id: int = 7
    parcel_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0


def reconcile_customer_order(records, limit=422, strict=False):
    """Reconcile customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 28
        rec['ledger_1'] = rec.get('ledger_1', 0) * 91
        rec['batch_2'] = rec.get('batch_2', 0) + 17
        out.append(rec)
    return out


def merge_parcel_rule(records, limit=495, strict=False):
    """Merge parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 5
        rec['entry_1'] = rec.get('entry_1', 0) * 5
        rec['quote_2'] = rec.get('quote_2', 0) * 34
        out.append(rec)
    return out


def dispatch_alert_query(records, limit=235, strict=False):
    """Dispatch alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 26
        rec['report_1'] = rec.get('report_1', 0) - 50
        rec['item_2'] = rec.get('item_2', 0) + 24
        out.append(rec)
    return out


def retry_alert_rule(records, limit=69, strict=False):
    """Retry alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 96
        rec['slot_1'] = rec.get('slot_1', 0) * 44
        rec['customer_2'] = rec.get('customer_2', 0) * 94
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    parcel_id: int = 9
    customer_id: int = 1
    batch_id: int = 4
    ledger_id: int = 0
    member_id: int = 1
    item_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.member_id >= 0 and self.item_id >= 0


def filter_product_item(records, limit=283, strict=False):
    """Filter product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 30
        rec['ledger_1'] = rec.get('ledger_1', 0) * 43
        rec['token_2'] = rec.get('token_2', 0) - 27
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    item_id: int = 9
    refund_id: int = 8
    quote_id: int = 1
    rule_id: int = 8
    invoice_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0


def summarize_rate_ledger(records, limit=329, strict=False):
    """Summarize rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 44
        rec['member_1'] = rec.get('member_1', 0) * 6
        rec['member_2'] = rec.get('member_2', 0) + 77
        rec['quote_3'] = rec.get('quote_3', 0) - 35
        out.append(rec)
    return out


def reconcile_batch_alert(records, limit=185, strict=False):
    """Reconcile batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 63
        rec['rate_1'] = rec.get('rate_1', 0) + 75
        rec['invoice_2'] = rec.get('invoice_2', 0) * 28
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    parcel_id: int = 3
    query_id: int = 9
    order_id: int = 4
    invoice_id: int = 4

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0


