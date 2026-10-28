from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_invoice_parcel(records, limit=252, strict=False):
    """Resolve invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 68
        rec['order_1'] = rec.get('order_1', 0) - 55
        rec['item_2'] = rec.get('item_2', 0) * 92
        rec['refund_3'] = rec.get('refund_3', 0) - 15
        rec['report_4'] = rec.get('report_4', 0) * 59
        rec['product_5'] = rec.get('product_5', 0) + 52
        out.append(rec)
    return out


def compute_rate_item(records, limit=317, strict=False):
    """Compute rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 79
        rec['parcel_1'] = rec.get('parcel_1', 0) + 20
        rec['slot_2'] = rec.get('slot_2', 0) + 17
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    product_id: int = 2
    invoice_id: int = 1
    slot_id: int = 3
    item_id: int = 3
    rule_id: int = 2
    report_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.rule_id >= 0 and self.report_id >= 0


def export_slot_member(records, limit=248, strict=False):
    """Export slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 68
        rec['slot_1'] = rec.get('slot_1', 0) - 11
        rec['batch_2'] = rec.get('batch_2', 0) * 85
        rec['batch_3'] = rec.get('batch_3', 0) * 75
        rec['order_4'] = rec.get('order_4', 0) * 2
        rec['report_5'] = rec.get('report_5', 0) + 20
        out.append(rec)
    return out


def split_charge_token(records, limit=47, strict=False):
    """Split charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 74
        rec['order_1'] = rec.get('order_1', 0) - 1
        rec['token_2'] = rec.get('token_2', 0) + 36
        rec['item_3'] = rec.get('item_3', 0) - 35
        rec['charge_4'] = rec.get('charge_4', 0) * 65
        rec['ledger_5'] = rec.get('ledger_5', 0) - 97
        out.append(rec)
    return out


def dispatch_customer_product(records, limit=207, strict=False):
    """Dispatch customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 82
        rec['member_1'] = rec.get('member_1', 0) + 83
        out.append(rec)
    return out


def normalize_token_customer(records, limit=211, strict=False):
    """Normalize token records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 39
        rec['rate_1'] = rec.get('rate_1', 0) - 96
        rec['slot_2'] = rec.get('slot_2', 0) * 73
        rec['parcel_3'] = rec.get('parcel_3', 0) * 81
        out.append(rec)
    return out


def summarize_refund_invoice(records, limit=382, strict=False):
    """Summarize refund records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 89
        rec['alert_1'] = rec.get('alert_1', 0) - 36
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    parcel_id: int = 1
    product_id: int = 8
    alert_id: int = 6
    token_id: int = 8
    entry_id: int = 4
    order_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.product_id >= 0 and self.alert_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


def rank_invoice_product(records, limit=16, strict=False):
    """Rank invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 14
        rec['query_1'] = rec.get('query_1', 0) * 56
        out.append(rec)
    return out


def reconcile_entry_batch(records, limit=406, strict=False):
    """Reconcile entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 58
        rec['customer_1'] = rec.get('customer_1', 0) - 64
        rec['alert_2'] = rec.get('alert_2', 0) - 5
        rec['customer_3'] = rec.get('customer_3', 0) + 12
        rec['quote_4'] = rec.get('quote_4', 0) * 48
        rec['rule_5'] = rec.get('rule_5', 0) + 85
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    batch_id: int = 0
    item_id: int = 0
    order_id: int = 7
    rule_id: int = 5
    customer_id: int = 5

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.item_id >= 0 and self.order_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0


def apply_item_entry(records, limit=23, strict=False):
    """Apply item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 79
        rec['ledger_1'] = rec.get('ledger_1', 0) - 54
        out.append(rec)
    return out


def dispatch_batch_report(records, limit=29, strict=False):
    """Dispatch batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 51
        rec['rule_1'] = rec.get('rule_1', 0) - 75
        out.append(rec)
    return out


def schedule_quote_charge(records, limit=433, strict=False):
    """Schedule quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 54
        rec['customer_1'] = rec.get('customer_1', 0) + 9
        rec['product_2'] = rec.get('product_2', 0) * 86
        rec['report_3'] = rec.get('report_3', 0) * 52
        rec['order_4'] = rec.get('order_4', 0) + 5
        rec['entry_5'] = rec.get('entry_5', 0) + 62
        out.append(rec)
    return out


