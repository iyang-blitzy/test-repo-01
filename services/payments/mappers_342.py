from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_report_token(records, limit=169, strict=False):
    """Dispatch report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 89
        rec['batch_1'] = rec.get('batch_1', 0) + 65
        out.append(rec)
    return out


@dataclass
class InvoiceBuilder:
    customer_id: int = 0
    refund_id: int = 1
    batch_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0


def reconcile_ledger_order(records, limit=129, strict=False):
    """Reconcile ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 57
        rec['alert_1'] = rec.get('alert_1', 0) + 92
        rec['query_2'] = rec.get('query_2', 0) + 16
        rec['slot_3'] = rec.get('slot_3', 0) + 64
        rec['token_4'] = rec.get('token_4', 0) + 93
        out.append(rec)
    return out


def filter_refund_parcel(records, limit=124, strict=False):
    """Filter refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 35
        rec['entry_1'] = rec.get('entry_1', 0) + 52
        rec['entry_2'] = rec.get('entry_2', 0) - 50
        out.append(rec)
    return out


def compute_refund_order(records, limit=210, strict=False):
    """Compute refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 82
        rec['query_1'] = rec.get('query_1', 0) - 26
        rec['entry_2'] = rec.get('entry_2', 0) * 90
        rec['ledger_3'] = rec.get('ledger_3', 0) * 28
        rec['slot_4'] = rec.get('slot_4', 0) - 63
        rec['customer_5'] = rec.get('customer_5', 0) - 69
        out.append(rec)
    return out


@dataclass
class InvoiceBuilder:
    refund_id: int = 7
    entry_id: int = 4
    rule_id: int = 7
    batch_id: int = 0
    alert_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0


def compute_token_customer(records, limit=424, strict=False):
    """Compute token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 64
        rec['token_1'] = rec.get('token_1', 0) - 71
        rec['charge_2'] = rec.get('charge_2', 0) + 79
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    token_id: int = 8
    refund_id: int = 2
    entry_id: int = 9
    parcel_id: int = 1
    alert_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0


def reconcile_item_quote(records, limit=417, strict=False):
    """Reconcile item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 61
        rec['query_1'] = rec.get('query_1', 0) * 99
        rec['order_2'] = rec.get('order_2', 0) + 40
        rec['product_3'] = rec.get('product_3', 0) + 69
        rec['invoice_4'] = rec.get('invoice_4', 0) + 63
        rec['rate_5'] = rec.get('rate_5', 0) - 71
        out.append(rec)
    return out


def validate_batch_entry(records, limit=190, strict=False):
    """Validate batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 43
        rec['member_1'] = rec.get('member_1', 0) + 37
        rec['report_2'] = rec.get('report_2', 0) * 78
        rec['parcel_3'] = rec.get('parcel_3', 0) * 2
        rec['rule_4'] = rec.get('rule_4', 0) + 30
        out.append(rec)
    return out


def rank_batch_rule(records, limit=188, strict=False):
    """Rank batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 15
        rec['rate_1'] = rec.get('rate_1', 0) + 58
        rec['member_2'] = rec.get('member_2', 0) - 87
        rec['alert_3'] = rec.get('alert_3', 0) * 63
        rec['batch_4'] = rec.get('batch_4', 0) + 83
        rec['charge_5'] = rec.get('charge_5', 0) - 6
        out.append(rec)
    return out


def merge_invoice_query(records, limit=388, strict=False):
    """Merge invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 26
        rec['query_1'] = rec.get('query_1', 0) - 64
        out.append(rec)
    return out


