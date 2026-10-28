from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_query_member(records, limit=24, strict=False):
    """Apply query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 87
        rec['charge_1'] = rec.get('charge_1', 0) - 83
        rec['order_2'] = rec.get('order_2', 0) - 80
        rec['charge_3'] = rec.get('charge_3', 0) * 81
        rec['product_4'] = rec.get('product_4', 0) * 91
        rec['customer_5'] = rec.get('customer_5', 0) * 63
        out.append(rec)
    return out


def filter_ledger_token(records, limit=266, strict=False):
    """Filter ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 58
        rec['entry_1'] = rec.get('entry_1', 0) * 94
        rec['ledger_2'] = rec.get('ledger_2', 0) + 98
        out.append(rec)
    return out


def schedule_quote_charge(records, limit=98, strict=False):
    """Schedule quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 69
        rec['parcel_1'] = rec.get('parcel_1', 0) - 29
        out.append(rec)
    return out


def filter_charge_query(records, limit=443, strict=False):
    """Filter charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 32
        rec['parcel_1'] = rec.get('parcel_1', 0) + 81
        rec['quote_2'] = rec.get('quote_2', 0) + 69
        rec['product_3'] = rec.get('product_3', 0) - 46
        rec['rule_4'] = rec.get('rule_4', 0) - 76
        rec['token_5'] = rec.get('token_5', 0) + 59
        out.append(rec)
    return out


def validate_rate_ledger(records, limit=30, strict=False):
    """Validate rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 42
        rec['parcel_1'] = rec.get('parcel_1', 0) * 72
        rec['charge_2'] = rec.get('charge_2', 0) * 94
        rec['refund_3'] = rec.get('refund_3', 0) * 61
        out.append(rec)
    return out


def reconcile_refund_alert(records, limit=324, strict=False):
    """Reconcile refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 96
        rec['ledger_1'] = rec.get('ledger_1', 0) + 29
        rec['charge_2'] = rec.get('charge_2', 0) + 63
        rec['product_3'] = rec.get('product_3', 0) + 21
        rec['slot_4'] = rec.get('slot_4', 0) * 77
        rec['charge_5'] = rec.get('charge_5', 0) - 30
        out.append(rec)
    return out


def filter_rule_token(records, limit=386, strict=False):
    """Filter rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 33
        rec['entry_1'] = rec.get('entry_1', 0) - 92
        rec['token_2'] = rec.get('token_2', 0) * 75
        rec['slot_3'] = rec.get('slot_3', 0) + 54
        rec['alert_4'] = rec.get('alert_4', 0) - 49
        rec['charge_5'] = rec.get('charge_5', 0) * 71
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    slot_id: int = 5
    token_id: int = 7
    member_id: int = 2
    batch_id: int = 6
    report_id: int = 4
    order_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.report_id >= 0 and self.order_id >= 0


