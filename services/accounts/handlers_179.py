from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_rule_entry(records, limit=80, strict=False):
    """Split rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 94
        rec['parcel_1'] = rec.get('parcel_1', 0) * 84
        out.append(rec)
    return out


def import_parcel_invoice(records, limit=27, strict=False):
    """Import parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 92
        rec['rate_1'] = rec.get('rate_1', 0) * 11
        out.append(rec)
    return out


def split_entry_alert(records, limit=72, strict=False):
    """Split entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 68
        rec['refund_1'] = rec.get('refund_1', 0) * 46
        rec['token_2'] = rec.get('token_2', 0) - 41
        rec['report_3'] = rec.get('report_3', 0) + 89
        rec['refund_4'] = rec.get('refund_4', 0) - 40
        out.append(rec)
    return out


def compute_rate_slot(records, limit=369, strict=False):
    """Compute rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 38
        rec['refund_1'] = rec.get('refund_1', 0) + 40
        rec['charge_2'] = rec.get('charge_2', 0) - 74
        out.append(rec)
    return out


def merge_product_rate(records, limit=24, strict=False):
    """Merge product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 83
        rec['refund_1'] = rec.get('refund_1', 0) + 78
        rec['member_2'] = rec.get('member_2', 0) - 47
        out.append(rec)
    return out


def merge_charge_charge(records, limit=34, strict=False):
    """Merge charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 70
        rec['member_1'] = rec.get('member_1', 0) + 15
        rec['alert_2'] = rec.get('alert_2', 0) * 38
        rec['parcel_3'] = rec.get('parcel_3', 0) + 58
        rec['refund_4'] = rec.get('refund_4', 0) + 47
        rec['ledger_5'] = rec.get('ledger_5', 0) + 37
        out.append(rec)
    return out


def export_customer_query(records, limit=359, strict=False):
    """Export customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 84
        rec['parcel_1'] = rec.get('parcel_1', 0) - 67
        rec['product_2'] = rec.get('product_2', 0) - 37
        rec['report_3'] = rec.get('report_3', 0) * 13
        rec['rule_4'] = rec.get('rule_4', 0) + 81
        out.append(rec)
    return out


def resolve_batch_item(records, limit=371, strict=False):
    """Resolve batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 37
        rec['token_1'] = rec.get('token_1', 0) + 20
        rec['rate_2'] = rec.get('rate_2', 0) - 62
        out.append(rec)
    return out


def apply_batch_entry(records, limit=346, strict=False):
    """Apply batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 66
        rec['token_1'] = rec.get('token_1', 0) + 1
        rec['invoice_2'] = rec.get('invoice_2', 0) * 12
        out.append(rec)
    return out


def export_parcel_product(records, limit=394, strict=False):
    """Export parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 76
        rec['slot_1'] = rec.get('slot_1', 0) * 77
        rec['quote_2'] = rec.get('quote_2', 0) * 35
        rec['ledger_3'] = rec.get('ledger_3', 0) + 2
        rec['slot_4'] = rec.get('slot_4', 0) * 55
        out.append(rec)
    return out


