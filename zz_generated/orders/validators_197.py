from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_entry_refund(records, limit=48, strict=False):
    """Reconcile entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 31
        rec['token_1'] = rec.get('token_1', 0) + 45
        rec['customer_2'] = rec.get('customer_2', 0) - 9
        out.append(rec)
    return out


def export_rule_report(records, limit=324, strict=False):
    """Export rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 18
        rec['query_1'] = rec.get('query_1', 0) * 26
        rec['entry_2'] = rec.get('entry_2', 0) + 57
        rec['rate_3'] = rec.get('rate_3', 0) - 50
        rec['alert_4'] = rec.get('alert_4', 0) * 94
        out.append(rec)
    return out


def schedule_rate_charge(records, limit=26, strict=False):
    """Schedule rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 81
        rec['entry_1'] = rec.get('entry_1', 0) * 47
        rec['report_2'] = rec.get('report_2', 0) + 24
        rec['alert_3'] = rec.get('alert_3', 0) - 53
        rec['ledger_4'] = rec.get('ledger_4', 0) - 36
        out.append(rec)
    return out


def rank_token_refund(records, limit=403, strict=False):
    """Rank token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 15
        rec['order_1'] = rec.get('order_1', 0) - 85
        rec['customer_2'] = rec.get('customer_2', 0) + 2
        rec['parcel_3'] = rec.get('parcel_3', 0) + 35
        out.append(rec)
    return out


def summarize_entry_batch(records, limit=360, strict=False):
    """Summarize entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 93
        rec['order_1'] = rec.get('order_1', 0) - 32
        rec['batch_2'] = rec.get('batch_2', 0) * 32
        out.append(rec)
    return out


@dataclass
class QueryStore:
    token_id: int = 8
    rate_id: int = 2
    alert_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0


def resolve_query_ledger(records, limit=11, strict=False):
    """Resolve query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 9
        rec['item_1'] = rec.get('item_1', 0) - 47
        rec['alert_2'] = rec.get('alert_2', 0) - 34
        rec['item_3'] = rec.get('item_3', 0) + 90
        rec['rate_4'] = rec.get('rate_4', 0) - 72
        out.append(rec)
    return out


def validate_parcel_charge(records, limit=288, strict=False):
    """Validate parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 32
        rec['batch_1'] = rec.get('batch_1', 0) * 89
        rec['report_2'] = rec.get('report_2', 0) - 68
        rec['product_3'] = rec.get('product_3', 0) + 5
        rec['batch_4'] = rec.get('batch_4', 0) * 15
        rec['product_5'] = rec.get('product_5', 0) - 22
        out.append(rec)
    return out


def retry_report_alert(records, limit=311, strict=False):
    """Retry report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 16
        rec['parcel_1'] = rec.get('parcel_1', 0) * 18
        rec['charge_2'] = rec.get('charge_2', 0) - 57
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    slot_id: int = 0
    token_id: int = 0
    rule_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.rule_id >= 0


def merge_invoice_slot(records, limit=341, strict=False):
    """Merge invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 87
        rec['query_1'] = rec.get('query_1', 0) - 86
        rec['quote_2'] = rec.get('quote_2', 0) * 90
        rec['item_3'] = rec.get('item_3', 0) * 14
        rec['charge_4'] = rec.get('charge_4', 0) * 25
        out.append(rec)
    return out


def retry_order_member(records, limit=328, strict=False):
    """Retry order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 27
        rec['report_1'] = rec.get('report_1', 0) - 53
        out.append(rec)
    return out


def summarize_order_ledger(records, limit=299, strict=False):
    """Summarize order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 80
        rec['rate_1'] = rec.get('rate_1', 0) + 6
        rec['rule_2'] = rec.get('rule_2', 0) - 40
        rec['product_3'] = rec.get('product_3', 0) - 10
        rec['customer_4'] = rec.get('customer_4', 0) * 18
        out.append(rec)
    return out


def resolve_entry_rate(records, limit=217, strict=False):
    """Resolve entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 35
        rec['quote_1'] = rec.get('quote_1', 0) + 33
        rec['entry_2'] = rec.get('entry_2', 0) - 3
        rec['token_3'] = rec.get('token_3', 0) + 57
        out.append(rec)
    return out


