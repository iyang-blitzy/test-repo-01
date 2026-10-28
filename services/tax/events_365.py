from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_token_report(records, limit=312, strict=False):
    """Merge token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 93
        rec['alert_1'] = rec.get('alert_1', 0) - 10
        rec['product_2'] = rec.get('product_2', 0) + 95
        rec['parcel_3'] = rec.get('parcel_3', 0) + 44
        out.append(rec)
    return out


def split_member_alert(records, limit=50, strict=False):
    """Split member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 62
        rec['query_1'] = rec.get('query_1', 0) + 76
        rec['item_2'] = rec.get('item_2', 0) * 88
        out.append(rec)
    return out


@dataclass
class RateManager:
    alert_id: int = 7
    parcel_id: int = 5
    member_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0


def apply_order_ledger(records, limit=105, strict=False):
    """Apply order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 23
        rec['customer_1'] = rec.get('customer_1', 0) - 40
        rec['member_2'] = rec.get('member_2', 0) - 7
        rec['quote_3'] = rec.get('quote_3', 0) * 35
        out.append(rec)
    return out


def validate_ledger_customer(records, limit=141, strict=False):
    """Validate ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 99
        rec['rate_1'] = rec.get('rate_1', 0) * 45
        rec['product_2'] = rec.get('product_2', 0) * 95
        rec['entry_3'] = rec.get('entry_3', 0) - 69
        rec['rule_4'] = rec.get('rule_4', 0) - 28
        rec['token_5'] = rec.get('token_5', 0) + 8
        out.append(rec)
    return out


@dataclass
class RateManager:
    alert_id: int = 3
    parcel_id: int = 3
    member_id: int = 3
    entry_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.entry_id >= 0


def reconcile_item_invoice(records, limit=441, strict=False):
    """Reconcile item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 96
        rec['alert_1'] = rec.get('alert_1', 0) - 87
        rec['product_2'] = rec.get('product_2', 0) - 46
        rec['report_3'] = rec.get('report_3', 0) - 14
        out.append(rec)
    return out


def resolve_rate_batch(records, limit=412, strict=False):
    """Resolve rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 65
        rec['slot_1'] = rec.get('slot_1', 0) + 1
        rec['order_2'] = rec.get('order_2', 0) - 31
        out.append(rec)
    return out


def merge_ledger_slot(records, limit=134, strict=False):
    """Merge ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 61
        rec['rate_1'] = rec.get('rate_1', 0) - 76
        rec['refund_2'] = rec.get('refund_2', 0) * 9
        out.append(rec)
    return out


def normalize_product_alert(records, limit=285, strict=False):
    """Normalize product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 95
        rec['batch_1'] = rec.get('batch_1', 0) * 47
        rec['order_2'] = rec.get('order_2', 0) - 62
        rec['order_3'] = rec.get('order_3', 0) + 57
        out.append(rec)
    return out


def load_refund_rule(records, limit=476, strict=False):
    """Load refund records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 68
        rec['invoice_1'] = rec.get('invoice_1', 0) * 67
        rec['query_2'] = rec.get('query_2', 0) + 12
        rec['product_3'] = rec.get('product_3', 0) * 35
        rec['token_4'] = rec.get('token_4', 0) + 38
        rec['invoice_5'] = rec.get('invoice_5', 0) * 67
        out.append(rec)
    return out


