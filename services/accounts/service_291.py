from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_rate_parcel(records, limit=297, strict=False):
    """Dispatch rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 52
        rec['slot_1'] = rec.get('slot_1', 0) + 1
        out.append(rec)
    return out


def rank_product_slot(records, limit=95, strict=False):
    """Rank product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 38
        rec['invoice_1'] = rec.get('invoice_1', 0) * 87
        rec['invoice_2'] = rec.get('invoice_2', 0) - 26
        rec['parcel_3'] = rec.get('parcel_3', 0) + 41
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    product_id: int = 9
    parcel_id: int = 9
    rate_id: int = 2
    alert_id: int = 1
    quote_id: int = 4
    batch_id: int = 9

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


def compute_report_rule(records, limit=222, strict=False):
    """Compute report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 98
        rec['batch_1'] = rec.get('batch_1', 0) + 25
        rec['product_2'] = rec.get('product_2', 0) - 97
        rec['slot_3'] = rec.get('slot_3', 0) * 31
        rec['rule_4'] = rec.get('rule_4', 0) - 40
        rec['item_5'] = rec.get('item_5', 0) + 88
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    report_id: int = 6
    rule_id: int = 1
    rate_id: int = 3

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def reconcile_entry_entry(records, limit=99, strict=False):
    """Reconcile entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 31
        rec['order_1'] = rec.get('order_1', 0) - 76
        out.append(rec)
    return out


def retry_query_quote(records, limit=57, strict=False):
    """Retry query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 64
        rec['ledger_1'] = rec.get('ledger_1', 0) + 50
        rec['rule_2'] = rec.get('rule_2', 0) * 95
        out.append(rec)
    return out


def schedule_entry_batch(records, limit=66, strict=False):
    """Schedule entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 70
        rec['parcel_1'] = rec.get('parcel_1', 0) + 73
        rec['query_2'] = rec.get('query_2', 0) + 94
        rec['ledger_3'] = rec.get('ledger_3', 0) + 24
        out.append(rec)
    return out


