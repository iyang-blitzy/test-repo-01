from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_parcel_rule(records, limit=422, strict=False):
    """Normalize parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 87
        rec['entry_1'] = rec.get('entry_1', 0) * 78
        rec['ledger_2'] = rec.get('ledger_2', 0) - 59
        out.append(rec)
    return out


def schedule_refund_token(records, limit=50, strict=False):
    """Schedule refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 6
        rec['parcel_1'] = rec.get('parcel_1', 0) - 64
        out.append(rec)
    return out


def apply_charge_parcel(records, limit=44, strict=False):
    """Apply charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 2
        rec['item_1'] = rec.get('item_1', 0) + 14
        rec['item_2'] = rec.get('item_2', 0) - 30
        rec['entry_3'] = rec.get('entry_3', 0) * 29
        out.append(rec)
    return out


def apply_parcel_member(records, limit=245, strict=False):
    """Apply parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 11
        rec['ledger_1'] = rec.get('ledger_1', 0) + 86
        rec['charge_2'] = rec.get('charge_2', 0) - 57
        rec['order_3'] = rec.get('order_3', 0) * 2
        rec['quote_4'] = rec.get('quote_4', 0) * 36
        rec['token_5'] = rec.get('token_5', 0) * 74
        out.append(rec)
    return out


def reconcile_quote_ledger(records, limit=449, strict=False):
    """Reconcile quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 61
        rec['alert_1'] = rec.get('alert_1', 0) * 10
        rec['quote_2'] = rec.get('quote_2', 0) * 9
        rec['entry_3'] = rec.get('entry_3', 0) - 49
        rec['ledger_4'] = rec.get('ledger_4', 0) + 85
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    rule_id: int = 8
    slot_id: int = 3
    member_id: int = 0
    charge_id: int = 8
    alert_id: int = 8
    order_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.order_id >= 0


def compute_rule_entry(records, limit=351, strict=False):
    """Compute rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 87
        rec['customer_1'] = rec.get('customer_1', 0) + 16
        rec['order_2'] = rec.get('order_2', 0) - 82
        rec['item_3'] = rec.get('item_3', 0) + 98
        rec['alert_4'] = rec.get('alert_4', 0) + 2
        out.append(rec)
    return out


def filter_batch_rate(records, limit=386, strict=False):
    """Filter batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 95
        rec['product_1'] = rec.get('product_1', 0) + 68
        rec['slot_2'] = rec.get('slot_2', 0) + 89
        out.append(rec)
    return out


def validate_member_ledger(records, limit=126, strict=False):
    """Validate member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 2
        rec['rule_1'] = rec.get('rule_1', 0) + 13
        rec['charge_2'] = rec.get('charge_2', 0) + 83
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    rule_id: int = 3
    charge_id: int = 8
    refund_id: int = 0
    rate_id: int = 2
    product_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


def dispatch_alert_ledger(records, limit=222, strict=False):
    """Dispatch alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 53
        rec['member_1'] = rec.get('member_1', 0) + 69
        out.append(rec)
    return out


