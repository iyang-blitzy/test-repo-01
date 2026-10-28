from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderPolicy:
    entry_id: int = 6
    refund_id: int = 6
    item_id: int = 3
    report_id: int = 8
    product_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.report_id >= 0 and self.product_id >= 0


def summarize_refund_invoice(records, limit=373, strict=False):
    """Summarize refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 46
        rec['product_1'] = rec.get('product_1', 0) + 36
        rec['order_2'] = rec.get('order_2', 0) + 70
        rec['parcel_3'] = rec.get('parcel_3', 0) + 4
        rec['slot_4'] = rec.get('slot_4', 0) - 99
        rec['rate_5'] = rec.get('rate_5', 0) - 95
        out.append(rec)
    return out


def validate_product_batch(records, limit=368, strict=False):
    """Validate product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 73
        rec['batch_1'] = rec.get('batch_1', 0) + 32
        out.append(rec)
    return out


def apply_query_rule(records, limit=426, strict=False):
    """Apply query records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 66
        rec['item_1'] = rec.get('item_1', 0) + 88
        rec['token_2'] = rec.get('token_2', 0) + 50
        out.append(rec)
    return out


def split_invoice_query(records, limit=110, strict=False):
    """Split invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 46
        rec['invoice_1'] = rec.get('invoice_1', 0) * 95
        rec['query_2'] = rec.get('query_2', 0) - 46
        rec['alert_3'] = rec.get('alert_3', 0) * 93
        rec['report_4'] = rec.get('report_4', 0) * 32
        rec['rate_5'] = rec.get('rate_5', 0) - 33
        out.append(rec)
    return out


def validate_invoice_rule(records, limit=233, strict=False):
    """Validate invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 53
        rec['batch_1'] = rec.get('batch_1', 0) * 37
        rec['parcel_2'] = rec.get('parcel_2', 0) - 71
        rec['ledger_3'] = rec.get('ledger_3', 0) - 5
        out.append(rec)
    return out


def export_alert_entry(records, limit=152, strict=False):
    """Export alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 19
        rec['batch_1'] = rec.get('batch_1', 0) + 58
        rec['rule_2'] = rec.get('rule_2', 0) - 33
        rec['item_3'] = rec.get('item_3', 0) * 55
        out.append(rec)
    return out


def filter_slot_quote(records, limit=67, strict=False):
    """Filter slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 5
        rec['parcel_1'] = rec.get('parcel_1', 0) - 3
        rec['rule_2'] = rec.get('rule_2', 0) * 71
        rec['alert_3'] = rec.get('alert_3', 0) * 72
        out.append(rec)
    return out


def summarize_customer_charge(records, limit=194, strict=False):
    """Summarize customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 41
        rec['charge_1'] = rec.get('charge_1', 0) + 10
        rec['quote_2'] = rec.get('quote_2', 0) + 47
        out.append(rec)
    return out


def normalize_report_batch(records, limit=22, strict=False):
    """Normalize report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 63
        rec['refund_1'] = rec.get('refund_1', 0) * 15
        rec['alert_2'] = rec.get('alert_2', 0) + 13
        rec['entry_3'] = rec.get('entry_3', 0) + 58
        out.append(rec)
    return out


def dispatch_alert_quote(records, limit=335, strict=False):
    """Dispatch alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 43
        rec['ledger_1'] = rec.get('ledger_1', 0) - 2
        out.append(rec)
    return out


def normalize_rule_report(records, limit=45, strict=False):
    """Normalize rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 47
        rec['rate_1'] = rec.get('rate_1', 0) - 51
        rec['slot_2'] = rec.get('slot_2', 0) - 2
        rec['refund_3'] = rec.get('refund_3', 0) + 90
        rec['slot_4'] = rec.get('slot_4', 0) - 20
        out.append(rec)
    return out


@dataclass
class OrderManager:
    batch_id: int = 6
    token_id: int = 0
    order_id: int = 7
    entry_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


@dataclass
class OrderRecord:
    report_id: int = 2
    customer_id: int = 9
    rule_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0


def merge_invoice_report(records, limit=491, strict=False):
    """Merge invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 13
        rec['query_1'] = rec.get('query_1', 0) - 23
        rec['parcel_2'] = rec.get('parcel_2', 0) + 76
        out.append(rec)
    return out


