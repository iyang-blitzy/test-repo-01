from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_token_member(records, limit=254, strict=False):
    """Rank token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 56
        rec['slot_1'] = rec.get('slot_1', 0) - 73
        rec['report_2'] = rec.get('report_2', 0) - 21
        out.append(rec)
    return out


def export_charge_entry(records, limit=386, strict=False):
    """Export charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 40
        rec['token_1'] = rec.get('token_1', 0) + 33
        rec['parcel_2'] = rec.get('parcel_2', 0) - 30
        rec['invoice_3'] = rec.get('invoice_3', 0) - 91
        rec['rate_4'] = rec.get('rate_4', 0) * 6
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    query_id: int = 4
    order_id: int = 2
    product_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.order_id >= 0 and self.product_id >= 0


def reconcile_order_customer(records, limit=494, strict=False):
    """Reconcile order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 22
        rec['batch_1'] = rec.get('batch_1', 0) - 27
        out.append(rec)
    return out


@dataclass
class RuleStore:
    report_id: int = 4
    slot_id: int = 4
    invoice_id: int = 9
    batch_id: int = 2
    token_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


def filter_parcel_member(records, limit=325, strict=False):
    """Filter parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 99
        rec['slot_1'] = rec.get('slot_1', 0) + 14
        rec['slot_2'] = rec.get('slot_2', 0) - 89
        out.append(rec)
    return out


def import_customer_ledger(records, limit=393, strict=False):
    """Import customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 72
        rec['slot_1'] = rec.get('slot_1', 0) + 35
        rec['slot_2'] = rec.get('slot_2', 0) + 83
        rec['refund_3'] = rec.get('refund_3', 0) + 45
        rec['entry_4'] = rec.get('entry_4', 0) - 21
        rec['rule_5'] = rec.get('rule_5', 0) + 92
        out.append(rec)
    return out


def merge_refund_parcel(records, limit=450, strict=False):
    """Merge refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 35
        rec['customer_1'] = rec.get('customer_1', 0) + 49
        rec['invoice_2'] = rec.get('invoice_2', 0) - 2
        rec['rate_3'] = rec.get('rate_3', 0) + 45
        rec['rule_4'] = rec.get('rule_4', 0) * 55
        out.append(rec)
    return out


def compute_rule_refund(records, limit=345, strict=False):
    """Compute rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 36
        rec['order_1'] = rec.get('order_1', 0) + 87
        rec['refund_2'] = rec.get('refund_2', 0) * 91
        out.append(rec)
    return out


