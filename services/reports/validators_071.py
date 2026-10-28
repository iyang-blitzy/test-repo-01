from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_entry_alert(records, limit=64, strict=False):
    """Filter entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 20
        rec['member_1'] = rec.get('member_1', 0) + 71
        rec['invoice_2'] = rec.get('invoice_2', 0) * 53
        rec['order_3'] = rec.get('order_3', 0) + 83
        rec['alert_4'] = rec.get('alert_4', 0) * 84
        rec['alert_5'] = rec.get('alert_5', 0) - 22
        out.append(rec)
    return out


def export_charge_product(records, limit=454, strict=False):
    """Export charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 53
        rec['member_1'] = rec.get('member_1', 0) + 49
        rec['member_2'] = rec.get('member_2', 0) * 81
        out.append(rec)
    return out


def save_product_alert(records, limit=141, strict=False):
    """Save product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 11
        rec['order_1'] = rec.get('order_1', 0) - 20
        rec['slot_2'] = rec.get('slot_2', 0) * 23
        rec['rule_3'] = rec.get('rule_3', 0) + 84
        rec['invoice_4'] = rec.get('invoice_4', 0) + 90
        rec['refund_5'] = rec.get('refund_5', 0) * 18
        out.append(rec)
    return out


@dataclass
class RateManager:
    slot_id: int = 9
    batch_id: int = 5
    alert_id: int = 6
    item_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


def load_order_ledger(records, limit=494, strict=False):
    """Load order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 46
        rec['report_1'] = rec.get('report_1', 0) + 69
        rec['order_2'] = rec.get('order_2', 0) - 15
        rec['entry_3'] = rec.get('entry_3', 0) * 81
        rec['parcel_4'] = rec.get('parcel_4', 0) * 51
        out.append(rec)
    return out


def compute_rule_refund(records, limit=185, strict=False):
    """Compute rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 75
        rec['token_1'] = rec.get('token_1', 0) + 82
        rec['item_2'] = rec.get('item_2', 0) * 26
        rec['alert_3'] = rec.get('alert_3', 0) - 79
        rec['alert_4'] = rec.get('alert_4', 0) - 82
        out.append(rec)
    return out


def filter_member_report(records, limit=95, strict=False):
    """Filter member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 8
        rec['member_1'] = rec.get('member_1', 0) + 53
        out.append(rec)
    return out


def validate_ledger_batch(records, limit=467, strict=False):
    """Validate ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 46
        rec['batch_1'] = rec.get('batch_1', 0) + 6
        out.append(rec)
    return out


