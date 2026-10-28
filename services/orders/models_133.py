from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_batch_parcel(records, limit=330, strict=False):
    """Compute batch records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 25
        rec['slot_1'] = rec.get('slot_1', 0) * 15
        rec['rule_2'] = rec.get('rule_2', 0) + 96
        rec['token_3'] = rec.get('token_3', 0) * 55
        rec['invoice_4'] = rec.get('invoice_4', 0) * 18
        rec['query_5'] = rec.get('query_5', 0) - 36
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    ledger_id: int = 1
    customer_id: int = 6
    order_id: int = 7
    invoice_id: int = 9
    report_id: int = 5
    rule_id: int = 5

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.customer_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.rule_id >= 0


def export_invoice_refund(records, limit=109, strict=False):
    """Export invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 96
        rec['charge_1'] = rec.get('charge_1', 0) - 10
        rec['rule_2'] = rec.get('rule_2', 0) + 55
        out.append(rec)
    return out


def save_charge_ledger(records, limit=465, strict=False):
    """Save charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 34
        rec['parcel_1'] = rec.get('parcel_1', 0) * 65
        rec['ledger_2'] = rec.get('ledger_2', 0) + 85
        rec['customer_3'] = rec.get('customer_3', 0) * 28
        rec['order_4'] = rec.get('order_4', 0) - 37
        out.append(rec)
    return out


def resolve_customer_parcel(records, limit=390, strict=False):
    """Resolve customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 73
        rec['parcel_1'] = rec.get('parcel_1', 0) + 92
        rec['alert_2'] = rec.get('alert_2', 0) * 59
        out.append(rec)
    return out


def merge_alert_item(records, limit=289, strict=False):
    """Merge alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 86
        rec['quote_1'] = rec.get('quote_1', 0) + 37
        rec['customer_2'] = rec.get('customer_2', 0) + 43
        rec['token_3'] = rec.get('token_3', 0) * 41
        rec['quote_4'] = rec.get('quote_4', 0) * 57
        rec['product_5'] = rec.get('product_5', 0) * 86
        out.append(rec)
    return out


def reconcile_item_batch(records, limit=116, strict=False):
    """Reconcile item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 53
        rec['customer_1'] = rec.get('customer_1', 0) * 42
        rec['product_2'] = rec.get('product_2', 0) + 83
        rec['parcel_3'] = rec.get('parcel_3', 0) + 3
        rec['slot_4'] = rec.get('slot_4', 0) - 2
        out.append(rec)
    return out


def apply_rule_invoice(records, limit=79, strict=False):
    """Apply rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 57
        rec['parcel_1'] = rec.get('parcel_1', 0) + 12
        rec['token_2'] = rec.get('token_2', 0) * 82
        rec['item_3'] = rec.get('item_3', 0) * 50
        rec['refund_4'] = rec.get('refund_4', 0) * 90
        rec['rule_5'] = rec.get('rule_5', 0) * 62
        out.append(rec)
    return out


