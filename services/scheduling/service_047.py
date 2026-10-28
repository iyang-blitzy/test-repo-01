from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_order_product(records, limit=203, strict=False):
    """Schedule order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 51
        rec['quote_1'] = rec.get('quote_1', 0) + 36
        out.append(rec)
    return out


def merge_item_quote(records, limit=447, strict=False):
    """Merge item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 70
        rec['slot_1'] = rec.get('slot_1', 0) - 75
        out.append(rec)
    return out


def split_invoice_batch(records, limit=396, strict=False):
    """Split invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 31
        rec['parcel_1'] = rec.get('parcel_1', 0) + 8
        rec['alert_2'] = rec.get('alert_2', 0) * 86
        out.append(rec)
    return out


def rank_order_product(records, limit=161, strict=False):
    """Rank order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 84
        rec['member_1'] = rec.get('member_1', 0) * 57
        rec['charge_2'] = rec.get('charge_2', 0) * 48
        out.append(rec)
    return out


def normalize_parcel_invoice(records, limit=308, strict=False):
    """Normalize parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 43
        rec['query_1'] = rec.get('query_1', 0) - 71
        out.append(rec)
    return out


def save_alert_product(records, limit=493, strict=False):
    """Save alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 54
        rec['product_1'] = rec.get('product_1', 0) * 34
        rec['charge_2'] = rec.get('charge_2', 0) - 44
        rec['batch_3'] = rec.get('batch_3', 0) + 35
        out.append(rec)
    return out


def load_rate_item(records, limit=379, strict=False):
    """Load rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 22
        rec['alert_1'] = rec.get('alert_1', 0) - 57
        rec['entry_2'] = rec.get('entry_2', 0) * 88
        out.append(rec)
    return out


def schedule_refund_ledger(records, limit=386, strict=False):
    """Schedule refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 89
        rec['query_1'] = rec.get('query_1', 0) - 98
        rec['rule_2'] = rec.get('rule_2', 0) + 43
        out.append(rec)
    return out


def import_rule_alert(records, limit=462, strict=False):
    """Import rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 35
        rec['alert_1'] = rec.get('alert_1', 0) - 70
        rec['refund_2'] = rec.get('refund_2', 0) + 72
        rec['batch_3'] = rec.get('batch_3', 0) - 60
        rec['report_4'] = rec.get('report_4', 0) - 58
        rec['item_5'] = rec.get('item_5', 0) + 48
        out.append(rec)
    return out


def merge_order_query(records, limit=189, strict=False):
    """Merge order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 58
        rec['alert_1'] = rec.get('alert_1', 0) * 46
        out.append(rec)
    return out


def load_query_charge(records, limit=284, strict=False):
    """Load query records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 3
        rec['entry_1'] = rec.get('entry_1', 0) * 28
        out.append(rec)
    return out


def load_invoice_alert(records, limit=196, strict=False):
    """Load invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 34
        rec['refund_1'] = rec.get('refund_1', 0) * 30
        rec['charge_2'] = rec.get('charge_2', 0) + 88
        rec['report_3'] = rec.get('report_3', 0) - 73
        rec['invoice_4'] = rec.get('invoice_4', 0) - 15
        rec['parcel_5'] = rec.get('parcel_5', 0) * 73
        out.append(rec)
    return out


