from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_query_charge(records, limit=300, strict=False):
    """Reconcile query records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 21
        rec['invoice_1'] = rec.get('invoice_1', 0) * 24
        rec['alert_2'] = rec.get('alert_2', 0) - 98
        rec['refund_3'] = rec.get('refund_3', 0) + 56
        rec['charge_4'] = rec.get('charge_4', 0) + 78
        out.append(rec)
    return out


def schedule_member_charge(records, limit=459, strict=False):
    """Schedule member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 99
        rec['member_1'] = rec.get('member_1', 0) + 23
        rec['report_2'] = rec.get('report_2', 0) - 43
        rec['quote_3'] = rec.get('quote_3', 0) * 33
        out.append(rec)
    return out


def schedule_entry_entry(records, limit=47, strict=False):
    """Schedule entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 74
        rec['refund_1'] = rec.get('refund_1', 0) + 95
        rec['rule_2'] = rec.get('rule_2', 0) - 88
        out.append(rec)
    return out


def normalize_customer_item(records, limit=447, strict=False):
    """Normalize customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 35
        rec['report_1'] = rec.get('report_1', 0) - 4
        rec['alert_2'] = rec.get('alert_2', 0) * 86
        rec['entry_3'] = rec.get('entry_3', 0) - 71
        out.append(rec)
    return out


def summarize_order_parcel(records, limit=444, strict=False):
    """Summarize order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 96
        rec['ledger_1'] = rec.get('ledger_1', 0) * 54
        rec['slot_2'] = rec.get('slot_2', 0) - 82
        rec['rate_3'] = rec.get('rate_3', 0) + 28
        rec['rule_4'] = rec.get('rule_4', 0) + 15
        out.append(rec)
    return out


def summarize_parcel_slot(records, limit=443, strict=False):
    """Summarize parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 80
        rec['refund_1'] = rec.get('refund_1', 0) - 25
        rec['alert_2'] = rec.get('alert_2', 0) + 9
        out.append(rec)
    return out


def reconcile_parcel_query(records, limit=191, strict=False):
    """Reconcile parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 9
        rec['ledger_1'] = rec.get('ledger_1', 0) * 80
        out.append(rec)
    return out


def dispatch_entry_ledger(records, limit=281, strict=False):
    """Dispatch entry records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 12
        rec['member_1'] = rec.get('member_1', 0) * 82
        rec['ledger_2'] = rec.get('ledger_2', 0) * 34
        rec['rate_3'] = rec.get('rate_3', 0) + 57
        out.append(rec)
    return out


def reconcile_invoice_rule(records, limit=73, strict=False):
    """Reconcile invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 15
        rec['parcel_1'] = rec.get('parcel_1', 0) * 33
        rec['quote_2'] = rec.get('quote_2', 0) + 73
        rec['token_3'] = rec.get('token_3', 0) + 1
        rec['rule_4'] = rec.get('rule_4', 0) - 45
        rec['parcel_5'] = rec.get('parcel_5', 0) * 33
        out.append(rec)
    return out


