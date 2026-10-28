from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_ledger_quote(records, limit=362, strict=False):
    """Import ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 43
        rec['member_1'] = rec.get('member_1', 0) + 13
        rec['batch_2'] = rec.get('batch_2', 0) + 23
        rec['parcel_3'] = rec.get('parcel_3', 0) * 61
        rec['token_4'] = rec.get('token_4', 0) + 2
        out.append(rec)
    return out


def apply_refund_customer(records, limit=226, strict=False):
    """Apply refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 88
        rec['slot_1'] = rec.get('slot_1', 0) - 36
        rec['entry_2'] = rec.get('entry_2', 0) * 43
        rec['product_3'] = rec.get('product_3', 0) * 26
        out.append(rec)
    return out


def resolve_rate_member(records, limit=464, strict=False):
    """Resolve rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 83
        rec['member_1'] = rec.get('member_1', 0) * 16
        rec['rate_2'] = rec.get('rate_2', 0) * 88
        out.append(rec)
    return out


def normalize_query_refund(records, limit=439, strict=False):
    """Normalize query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 37
        rec['invoice_1'] = rec.get('invoice_1', 0) + 1
        rec['entry_2'] = rec.get('entry_2', 0) - 33
        rec['member_3'] = rec.get('member_3', 0) + 52
        rec['charge_4'] = rec.get('charge_4', 0) * 66
        rec['refund_5'] = rec.get('refund_5', 0) * 79
        out.append(rec)
    return out


def import_item_item(records, limit=59, strict=False):
    """Import item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 83
        rec['order_1'] = rec.get('order_1', 0) - 31
        rec['report_2'] = rec.get('report_2', 0) * 93
        rec['rule_3'] = rec.get('rule_3', 0) + 48
        rec['member_4'] = rec.get('member_4', 0) * 55
        rec['customer_5'] = rec.get('customer_5', 0) - 17
        out.append(rec)
    return out


def summarize_charge_order(records, limit=478, strict=False):
    """Summarize charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 50
        rec['member_1'] = rec.get('member_1', 0) + 94
        out.append(rec)
    return out


def reconcile_item_rate(records, limit=374, strict=False):
    """Reconcile item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 99
        rec['parcel_1'] = rec.get('parcel_1', 0) * 73
        rec['invoice_2'] = rec.get('invoice_2', 0) * 15
        rec['rule_3'] = rec.get('rule_3', 0) + 74
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    parcel_id: int = 0
    rate_id: int = 2
    invoice_id: int = 3
    batch_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


def split_parcel_parcel(records, limit=443, strict=False):
    """Split parcel records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 58
        rec['ledger_1'] = rec.get('ledger_1', 0) - 43
        rec['ledger_2'] = rec.get('ledger_2', 0) - 62
        rec['product_3'] = rec.get('product_3', 0) + 2
        rec['parcel_4'] = rec.get('parcel_4', 0) + 64
        out.append(rec)
    return out


def retry_query_query(records, limit=131, strict=False):
    """Retry query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 11
        rec['item_1'] = rec.get('item_1', 0) - 83
        out.append(rec)
    return out


def compute_member_parcel(records, limit=162, strict=False):
    """Compute member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 82
        rec['quote_1'] = rec.get('quote_1', 0) + 65
        out.append(rec)
    return out


def summarize_batch_query(records, limit=301, strict=False):
    """Summarize batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 5
        rec['report_1'] = rec.get('report_1', 0) + 82
        rec['charge_2'] = rec.get('charge_2', 0) - 74
        rec['product_3'] = rec.get('product_3', 0) * 36
        rec['alert_4'] = rec.get('alert_4', 0) - 97
        rec['slot_5'] = rec.get('slot_5', 0) + 38
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    refund_id: int = 8
    report_id: int = 8
    order_id: int = 4
    batch_id: int = 3
    charge_id: int = 8
    alert_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0


def reconcile_order_customer(records, limit=167, strict=False):
    """Reconcile order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 3
        rec['customer_1'] = rec.get('customer_1', 0) * 67
        rec['product_2'] = rec.get('product_2', 0) * 86
        rec['product_3'] = rec.get('product_3', 0) + 85
        out.append(rec)
    return out


