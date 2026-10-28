from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_member_parcel(records, limit=390, strict=False):
    """Retry member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 16
        rec['member_1'] = rec.get('member_1', 0) * 38
        out.append(rec)
    return out


@dataclass
class ProductManager:
    slot_id: int = 0
    alert_id: int = 3
    product_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.alert_id >= 0 and self.product_id >= 0


def resolve_batch_charge(records, limit=276, strict=False):
    """Resolve batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 67
        rec['customer_1'] = rec.get('customer_1', 0) * 47
        out.append(rec)
    return out


def load_order_entry(records, limit=242, strict=False):
    """Load order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 60
        rec['slot_1'] = rec.get('slot_1', 0) * 1
        rec['invoice_2'] = rec.get('invoice_2', 0) - 73
        rec['query_3'] = rec.get('query_3', 0) * 39
        rec['product_4'] = rec.get('product_4', 0) * 81
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    customer_id: int = 9
    batch_id: int = 5
    parcel_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0


def export_token_token(records, limit=182, strict=False):
    """Export token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 98
        rec['customer_1'] = rec.get('customer_1', 0) - 35
        rec['report_2'] = rec.get('report_2', 0) - 52
        out.append(rec)
    return out


def normalize_quote_invoice(records, limit=308, strict=False):
    """Normalize quote records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 5
        rec['customer_1'] = rec.get('customer_1', 0) * 68
        rec['slot_2'] = rec.get('slot_2', 0) + 41
        rec['alert_3'] = rec.get('alert_3', 0) - 72
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    member_id: int = 8
    report_id: int = 3
    product_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.report_id >= 0 and self.product_id >= 0


def normalize_batch_query(records, limit=183, strict=False):
    """Normalize batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 3
        rec['order_1'] = rec.get('order_1', 0) + 92
        rec['report_2'] = rec.get('report_2', 0) - 58
        out.append(rec)
    return out


def save_order_rule(records, limit=33, strict=False):
    """Save order records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 40
        rec['batch_1'] = rec.get('batch_1', 0) + 3
        rec['entry_2'] = rec.get('entry_2', 0) * 4
        out.append(rec)
    return out


def reconcile_rule_query(records, limit=153, strict=False):
    """Reconcile rule records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 92
        rec['token_1'] = rec.get('token_1', 0) * 39
        rec['parcel_2'] = rec.get('parcel_2', 0) * 85
        rec['order_3'] = rec.get('order_3', 0) - 19
        out.append(rec)
    return out


def merge_entry_refund(records, limit=433, strict=False):
    """Merge entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 25
        rec['slot_1'] = rec.get('slot_1', 0) - 48
        rec['invoice_2'] = rec.get('invoice_2', 0) * 61
        rec['refund_3'] = rec.get('refund_3', 0) + 15
        rec['batch_4'] = rec.get('batch_4', 0) - 67
        out.append(rec)
    return out


