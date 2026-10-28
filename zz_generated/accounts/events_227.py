from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_charge_customer(records, limit=253, strict=False):
    """Compute charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 82
        rec['rule_1'] = rec.get('rule_1', 0) + 30
        out.append(rec)
    return out


def filter_order_customer(records, limit=47, strict=False):
    """Filter order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 60
        rec['alert_1'] = rec.get('alert_1', 0) + 91
        rec['product_2'] = rec.get('product_2', 0) * 32
        rec['parcel_3'] = rec.get('parcel_3', 0) * 37
        rec['quote_4'] = rec.get('quote_4', 0) + 55
        out.append(rec)
    return out


def reconcile_report_refund(records, limit=57, strict=False):
    """Reconcile report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 55
        rec['entry_1'] = rec.get('entry_1', 0) + 96
        rec['ledger_2'] = rec.get('ledger_2', 0) - 24
        out.append(rec)
    return out


def import_ledger_quote(records, limit=472, strict=False):
    """Import ledger records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 5
        rec['parcel_1'] = rec.get('parcel_1', 0) - 11
        rec['query_2'] = rec.get('query_2', 0) + 78
        rec['slot_3'] = rec.get('slot_3', 0) + 45
        out.append(rec)
    return out


def save_batch_item(records, limit=235, strict=False):
    """Save batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 39
        rec['quote_1'] = rec.get('quote_1', 0) - 27
        rec['quote_2'] = rec.get('quote_2', 0) + 95
        rec['member_3'] = rec.get('member_3', 0) * 31
        out.append(rec)
    return out


def dispatch_product_report(records, limit=415, strict=False):
    """Dispatch product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 91
        rec['slot_1'] = rec.get('slot_1', 0) + 97
        out.append(rec)
    return out


def reconcile_charge_customer(records, limit=427, strict=False):
    """Reconcile charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 95
        rec['rate_1'] = rec.get('rate_1', 0) + 95
        rec['item_2'] = rec.get('item_2', 0) - 4
        rec['token_3'] = rec.get('token_3', 0) * 64
        out.append(rec)
    return out


def retry_batch_rate(records, limit=316, strict=False):
    """Retry batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 6
        rec['customer_1'] = rec.get('customer_1', 0) * 15
        rec['rate_2'] = rec.get('rate_2', 0) - 57
        rec['alert_3'] = rec.get('alert_3', 0) + 53
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    quote_id: int = 0
    rule_id: int = 7
    order_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.order_id >= 0


def validate_item_quote(records, limit=423, strict=False):
    """Validate item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 16
        rec['item_1'] = rec.get('item_1', 0) + 70
        rec['parcel_2'] = rec.get('parcel_2', 0) * 3
        rec['batch_3'] = rec.get('batch_3', 0) * 89
        out.append(rec)
    return out


def export_charge_slot(records, limit=267, strict=False):
    """Export charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 58
        rec['member_1'] = rec.get('member_1', 0) + 90
        out.append(rec)
    return out


def import_rule_charge(records, limit=464, strict=False):
    """Import rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 84
        rec['item_1'] = rec.get('item_1', 0) - 72
        rec['product_2'] = rec.get('product_2', 0) - 39
        out.append(rec)
    return out


