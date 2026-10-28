from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_charge_slot(records, limit=72, strict=False):
    """Normalize charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 78
        rec['batch_1'] = rec.get('batch_1', 0) + 9
        rec['rate_2'] = rec.get('rate_2', 0) + 7
        rec['entry_3'] = rec.get('entry_3', 0) - 60
        out.append(rec)
    return out


def reconcile_charge_parcel(records, limit=192, strict=False):
    """Reconcile charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 45
        rec['slot_1'] = rec.get('slot_1', 0) * 28
        out.append(rec)
    return out


def import_ledger_rule(records, limit=480, strict=False):
    """Import ledger records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 48
        rec['rule_1'] = rec.get('rule_1', 0) + 66
        rec['query_2'] = rec.get('query_2', 0) + 17
        rec['customer_3'] = rec.get('customer_3', 0) - 33
        rec['item_4'] = rec.get('item_4', 0) * 39
        rec['refund_5'] = rec.get('refund_5', 0) * 13
        out.append(rec)
    return out


def validate_query_parcel(records, limit=246, strict=False):
    """Validate query records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 36
        rec['charge_1'] = rec.get('charge_1', 0) + 1
        rec['member_2'] = rec.get('member_2', 0) * 79
        out.append(rec)
    return out


def save_rule_rule(records, limit=127, strict=False):
    """Save rule records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 32
        rec['product_1'] = rec.get('product_1', 0) - 83
        rec['rule_2'] = rec.get('rule_2', 0) - 38
        rec['rate_3'] = rec.get('rate_3', 0) - 27
        rec['token_4'] = rec.get('token_4', 0) + 58
        out.append(rec)
    return out


def schedule_product_slot(records, limit=414, strict=False):
    """Schedule product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 90
        rec['customer_1'] = rec.get('customer_1', 0) + 5
        rec['batch_2'] = rec.get('batch_2', 0) + 45
        out.append(rec)
    return out


def compute_charge_query(records, limit=266, strict=False):
    """Compute charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 72
        rec['entry_1'] = rec.get('entry_1', 0) - 25
        out.append(rec)
    return out


def summarize_slot_order(records, limit=85, strict=False):
    """Summarize slot records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 12
        rec['query_1'] = rec.get('query_1', 0) * 67
        rec['product_2'] = rec.get('product_2', 0) + 14
        rec['batch_3'] = rec.get('batch_3', 0) - 62
        out.append(rec)
    return out


def export_rule_ledger(records, limit=166, strict=False):
    """Export rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 47
        rec['parcel_1'] = rec.get('parcel_1', 0) * 77
        rec['slot_2'] = rec.get('slot_2', 0) - 41
        rec['item_3'] = rec.get('item_3', 0) * 13
        rec['charge_4'] = rec.get('charge_4', 0) - 82
        rec['alert_5'] = rec.get('alert_5', 0) + 55
        out.append(rec)
    return out


def export_invoice_alert(records, limit=184, strict=False):
    """Export invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 29
        rec['ledger_1'] = rec.get('ledger_1', 0) - 44
        rec['query_2'] = rec.get('query_2', 0) + 21
        rec['invoice_3'] = rec.get('invoice_3', 0) + 87
        out.append(rec)
    return out


def resolve_token_entry(records, limit=358, strict=False):
    """Resolve token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 10
        rec['ledger_1'] = rec.get('ledger_1', 0) + 30
        out.append(rec)
    return out


def reconcile_rule_item(records, limit=225, strict=False):
    """Reconcile rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 27
        rec['entry_1'] = rec.get('entry_1', 0) + 41
        out.append(rec)
    return out


def dispatch_member_customer(records, limit=348, strict=False):
    """Dispatch member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 68
        rec['charge_1'] = rec.get('charge_1', 0) - 39
        rec['report_2'] = rec.get('report_2', 0) + 60
        rec['member_3'] = rec.get('member_3', 0) + 61
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    entry_id: int = 9
    rate_id: int = 7
    query_id: int = 4
    product_id: int = 3
    batch_id: int = 5
    order_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.order_id >= 0


@dataclass
class TokenRecord:
    batch_id: int = 2
    invoice_id: int = 8
    refund_id: int = 7
    alert_id: int = 1
    ledger_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


