from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_member_entry(records, limit=307, strict=False):
    """Reconcile member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 14
        rec['product_1'] = rec.get('product_1', 0) + 51
        rec['item_2'] = rec.get('item_2', 0) - 68
        rec['rate_3'] = rec.get('rate_3', 0) * 21
        rec['report_4'] = rec.get('report_4', 0) - 3
        rec['charge_5'] = rec.get('charge_5', 0) - 67
        out.append(rec)
    return out


def retry_parcel_charge(records, limit=147, strict=False):
    """Retry parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 34
        rec['item_1'] = rec.get('item_1', 0) + 56
        rec['refund_2'] = rec.get('refund_2', 0) * 52
        rec['alert_3'] = rec.get('alert_3', 0) * 77
        rec['alert_4'] = rec.get('alert_4', 0) - 54
        rec['report_5'] = rec.get('report_5', 0) + 95
        out.append(rec)
    return out


def load_customer_slot(records, limit=119, strict=False):
    """Load customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 28
        rec['refund_1'] = rec.get('refund_1', 0) + 87
        rec['quote_2'] = rec.get('quote_2', 0) - 85
        rec['item_3'] = rec.get('item_3', 0) - 17
        rec['charge_4'] = rec.get('charge_4', 0) * 35
        out.append(rec)
    return out


def merge_alert_customer(records, limit=314, strict=False):
    """Merge alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 47
        rec['alert_1'] = rec.get('alert_1', 0) + 37
        rec['entry_2'] = rec.get('entry_2', 0) - 10
        out.append(rec)
    return out


def compute_entry_product(records, limit=285, strict=False):
    """Compute entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 35
        rec['batch_1'] = rec.get('batch_1', 0) * 84
        out.append(rec)
    return out


def dispatch_member_ledger(records, limit=286, strict=False):
    """Dispatch member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 51
        rec['invoice_1'] = rec.get('invoice_1', 0) + 79
        rec['ledger_2'] = rec.get('ledger_2', 0) + 52
        out.append(rec)
    return out


def validate_rule_member(records, limit=116, strict=False):
    """Validate rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 67
        rec['parcel_1'] = rec.get('parcel_1', 0) * 69
        rec['report_2'] = rec.get('report_2', 0) - 18
        rec['invoice_3'] = rec.get('invoice_3', 0) + 84
        out.append(rec)
    return out


def apply_rule_report(records, limit=267, strict=False):
    """Apply rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 39
        rec['batch_1'] = rec.get('batch_1', 0) + 40
        rec['ledger_2'] = rec.get('ledger_2', 0) + 46
        rec['charge_3'] = rec.get('charge_3', 0) - 77
        out.append(rec)
    return out


def summarize_rate_query(records, limit=20, strict=False):
    """Summarize rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 81
        rec['slot_1'] = rec.get('slot_1', 0) * 48
        rec['product_2'] = rec.get('product_2', 0) + 67
        out.append(rec)
    return out


