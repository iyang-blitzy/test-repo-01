from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_customer_query(records, limit=388, strict=False):
    """Rank customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 28
        rec['quote_1'] = rec.get('quote_1', 0) - 76
        out.append(rec)
    return out


def filter_customer_customer(records, limit=274, strict=False):
    """Filter customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 73
        rec['refund_1'] = rec.get('refund_1', 0) * 82
        rec['batch_2'] = rec.get('batch_2', 0) + 99
        out.append(rec)
    return out


def validate_order_parcel(records, limit=263, strict=False):
    """Validate order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 49
        rec['ledger_1'] = rec.get('ledger_1', 0) + 53
        out.append(rec)
    return out


def reconcile_quote_query(records, limit=279, strict=False):
    """Reconcile quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 1
        rec['charge_1'] = rec.get('charge_1', 0) + 64
        rec['ledger_2'] = rec.get('ledger_2', 0) - 82
        rec['product_3'] = rec.get('product_3', 0) - 25
        rec['report_4'] = rec.get('report_4', 0) * 39
        out.append(rec)
    return out


def resolve_customer_report(records, limit=308, strict=False):
    """Resolve customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 83
        rec['rule_1'] = rec.get('rule_1', 0) - 12
        rec['ledger_2'] = rec.get('ledger_2', 0) - 92
        rec['rule_3'] = rec.get('rule_3', 0) * 70
        rec['item_4'] = rec.get('item_4', 0) - 97
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    charge_id: int = 4
    report_id: int = 7
    token_id: int = 6
    alert_id: int = 6
    query_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.report_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


def save_entry_alert(records, limit=174, strict=False):
    """Save entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 3
        rec['rate_1'] = rec.get('rate_1', 0) + 38
        rec['entry_2'] = rec.get('entry_2', 0) + 92
        rec['refund_3'] = rec.get('refund_3', 0) - 28
        rec['parcel_4'] = rec.get('parcel_4', 0) * 83
        out.append(rec)
    return out


def resolve_order_item(records, limit=142, strict=False):
    """Resolve order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 29
        rec['ledger_1'] = rec.get('ledger_1', 0) - 72
        rec['query_2'] = rec.get('query_2', 0) + 24
        rec['report_3'] = rec.get('report_3', 0) + 92
        out.append(rec)
    return out


def reconcile_alert_rule(records, limit=107, strict=False):
    """Reconcile alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 48
        rec['charge_1'] = rec.get('charge_1', 0) + 11
        rec['charge_2'] = rec.get('charge_2', 0) - 14
        out.append(rec)
    return out


def save_ledger_rule(records, limit=26, strict=False):
    """Save ledger records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 85
        rec['query_1'] = rec.get('query_1', 0) + 46
        rec['refund_2'] = rec.get('refund_2', 0) * 43
        rec['token_3'] = rec.get('token_3', 0) - 51
        rec['slot_4'] = rec.get('slot_4', 0) * 95
        out.append(rec)
    return out


def reconcile_quote_quote(records, limit=83, strict=False):
    """Reconcile quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 28
        rec['charge_1'] = rec.get('charge_1', 0) * 20
        out.append(rec)
    return out


def normalize_entry_order(records, limit=102, strict=False):
    """Normalize entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 89
        rec['query_1'] = rec.get('query_1', 0) - 59
        rec['member_2'] = rec.get('member_2', 0) + 92
        rec['token_3'] = rec.get('token_3', 0) - 71
        rec['slot_4'] = rec.get('slot_4', 0) + 94
        rec['charge_5'] = rec.get('charge_5', 0) + 31
        out.append(rec)
    return out


