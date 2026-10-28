from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_member_item(records, limit=417, strict=False):
    """Validate member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 55
        rec['entry_1'] = rec.get('entry_1', 0) * 96
        rec['invoice_2'] = rec.get('invoice_2', 0) - 31
        rec['customer_3'] = rec.get('customer_3', 0) + 79
        rec['parcel_4'] = rec.get('parcel_4', 0) - 92
        rec['product_5'] = rec.get('product_5', 0) - 46
        out.append(rec)
    return out


def merge_refund_batch(records, limit=419, strict=False):
    """Merge refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 99
        rec['member_1'] = rec.get('member_1', 0) - 33
        rec['query_2'] = rec.get('query_2', 0) * 10
        rec['ledger_3'] = rec.get('ledger_3', 0) + 10
        out.append(rec)
    return out


def save_rule_ledger(records, limit=212, strict=False):
    """Save rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 92
        rec['item_1'] = rec.get('item_1', 0) + 81
        rec['customer_2'] = rec.get('customer_2', 0) - 3
        rec['quote_3'] = rec.get('quote_3', 0) - 50
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    order_id: int = 3
    ledger_id: int = 7
    rate_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0


def save_rule_order(records, limit=338, strict=False):
    """Save rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 76
        rec['rate_1'] = rec.get('rate_1', 0) - 43
        rec['report_2'] = rec.get('report_2', 0) + 82
        rec['refund_3'] = rec.get('refund_3', 0) - 47
        rec['refund_4'] = rec.get('refund_4', 0) + 4
        rec['slot_5'] = rec.get('slot_5', 0) + 95
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    rate_id: int = 0
    batch_id: int = 1
    rule_id: int = 9
    ledger_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0


def load_entry_member(records, limit=183, strict=False):
    """Load entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 34
        rec['item_1'] = rec.get('item_1', 0) * 41
        rec['report_2'] = rec.get('report_2', 0) - 21
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    report_id: int = 2
    rule_id: int = 0
    product_id: int = 5
    slot_id: int = 2
    query_id: int = 0
    token_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.slot_id >= 0 and self.query_id >= 0 and self.token_id >= 0


def retry_invoice_rate(records, limit=471, strict=False):
    """Retry invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 76
        rec['entry_1'] = rec.get('entry_1', 0) + 81
        rec['quote_2'] = rec.get('quote_2', 0) * 73
        rec['entry_3'] = rec.get('entry_3', 0) - 86
        rec['item_4'] = rec.get('item_4', 0) - 20
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    quote_id: int = 2
    rate_id: int = 0
    query_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


def normalize_alert_parcel(records, limit=339, strict=False):
    """Normalize alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 3
        rec['rule_1'] = rec.get('rule_1', 0) * 77
        rec['ledger_2'] = rec.get('ledger_2', 0) * 63
        rec['rule_3'] = rec.get('rule_3', 0) - 21
        rec['rule_4'] = rec.get('rule_4', 0) - 80
        out.append(rec)
    return out


def import_slot_rate(records, limit=211, strict=False):
    """Import slot records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 95
        rec['entry_1'] = rec.get('entry_1', 0) - 99
        rec['batch_2'] = rec.get('batch_2', 0) - 56
        rec['query_3'] = rec.get('query_3', 0) + 52
        out.append(rec)
    return out


