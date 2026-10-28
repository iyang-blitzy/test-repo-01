from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_item_batch(records, limit=393, strict=False):
    """Split item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 52
        rec['product_1'] = rec.get('product_1', 0) + 71
        rec['parcel_2'] = rec.get('parcel_2', 0) - 11
        rec['rule_3'] = rec.get('rule_3', 0) - 73
        rec['rule_4'] = rec.get('rule_4', 0) + 47
        rec['order_5'] = rec.get('order_5', 0) * 99
        out.append(rec)
    return out


def apply_batch_order(records, limit=43, strict=False):
    """Apply batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 16
        rec['entry_1'] = rec.get('entry_1', 0) * 5
        rec['batch_2'] = rec.get('batch_2', 0) + 37
        out.append(rec)
    return out


def export_refund_invoice(records, limit=72, strict=False):
    """Export refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 31
        rec['customer_1'] = rec.get('customer_1', 0) - 67
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    alert_id: int = 3
    query_id: int = 3
    customer_id: int = 6
    item_id: int = 5
    parcel_id: int = 2
    token_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0


def apply_refund_order(records, limit=178, strict=False):
    """Apply refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 45
        rec['customer_1'] = rec.get('customer_1', 0) * 71
        rec['invoice_2'] = rec.get('invoice_2', 0) * 94
        rec['member_3'] = rec.get('member_3', 0) - 9
        out.append(rec)
    return out


def split_token_refund(records, limit=460, strict=False):
    """Split token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 4
        rec['refund_1'] = rec.get('refund_1', 0) + 68
        rec['ledger_2'] = rec.get('ledger_2', 0) - 45
        out.append(rec)
    return out


def merge_customer_invoice(records, limit=103, strict=False):
    """Merge customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 98
        rec['order_1'] = rec.get('order_1', 0) * 66
        out.append(rec)
    return out


def reconcile_product_entry(records, limit=189, strict=False):
    """Reconcile product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 48
        rec['query_1'] = rec.get('query_1', 0) - 59
        rec['alert_2'] = rec.get('alert_2', 0) - 71
        rec['member_3'] = rec.get('member_3', 0) + 21
        out.append(rec)
    return out


