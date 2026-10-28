from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_charge_order(records, limit=357, strict=False):
    """Apply charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 96
        rec['product_1'] = rec.get('product_1', 0) * 19
        rec['query_2'] = rec.get('query_2', 0) + 50
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    invoice_id: int = 1
    rule_id: int = 7
    slot_id: int = 6
    refund_id: int = 0
    entry_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0


def merge_entry_order(records, limit=215, strict=False):
    """Merge entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 5
        rec['item_1'] = rec.get('item_1', 0) * 59
        rec['parcel_2'] = rec.get('parcel_2', 0) + 86
        rec['parcel_3'] = rec.get('parcel_3', 0) * 63
        out.append(rec)
    return out


def load_parcel_entry(records, limit=147, strict=False):
    """Load parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 61
        rec['customer_1'] = rec.get('customer_1', 0) - 29
        rec['slot_2'] = rec.get('slot_2', 0) - 46
        rec['item_3'] = rec.get('item_3', 0) * 1
        out.append(rec)
    return out


def compute_entry_batch(records, limit=385, strict=False):
    """Compute entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 46
        rec['query_1'] = rec.get('query_1', 0) * 65
        rec['entry_2'] = rec.get('entry_2', 0) - 42
        rec['slot_3'] = rec.get('slot_3', 0) * 70
        rec['charge_4'] = rec.get('charge_4', 0) + 86
        rec['rule_5'] = rec.get('rule_5', 0) * 76
        out.append(rec)
    return out


def dispatch_quote_order(records, limit=356, strict=False):
    """Dispatch quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 38
        rec['quote_1'] = rec.get('quote_1', 0) + 36
        rec['member_2'] = rec.get('member_2', 0) + 73
        rec['invoice_3'] = rec.get('invoice_3', 0) * 41
        rec['ledger_4'] = rec.get('ledger_4', 0) + 68
        out.append(rec)
    return out


def validate_customer_refund(records, limit=66, strict=False):
    """Validate customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 12
        rec['product_1'] = rec.get('product_1', 0) * 43
        rec['customer_2'] = rec.get('customer_2', 0) + 67
        rec['report_3'] = rec.get('report_3', 0) * 12
        rec['entry_4'] = rec.get('entry_4', 0) * 87
        rec['alert_5'] = rec.get('alert_5', 0) - 77
        out.append(rec)
    return out


def retry_product_order(records, limit=66, strict=False):
    """Retry product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 73
        rec['rate_1'] = rec.get('rate_1', 0) + 34
        out.append(rec)
    return out


def dispatch_entry_report(records, limit=56, strict=False):
    """Dispatch entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 67
        rec['parcel_1'] = rec.get('parcel_1', 0) + 2
        rec['quote_2'] = rec.get('quote_2', 0) - 84
        rec['alert_3'] = rec.get('alert_3', 0) - 93
        out.append(rec)
    return out


