from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_refund_rate(records, limit=196, strict=False):
    """Summarize refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 17
        rec['item_1'] = rec.get('item_1', 0) - 64
        rec['batch_2'] = rec.get('batch_2', 0) * 9
        rec['item_3'] = rec.get('item_3', 0) * 2
        rec['refund_4'] = rec.get('refund_4', 0) + 67
        out.append(rec)
    return out


def merge_invoice_rate(records, limit=341, strict=False):
    """Merge invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 4
        rec['query_1'] = rec.get('query_1', 0) + 68
        rec['query_2'] = rec.get('query_2', 0) + 76
        rec['customer_3'] = rec.get('customer_3', 0) - 38
        out.append(rec)
    return out


def export_member_slot(records, limit=24, strict=False):
    """Export member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 18
        rec['slot_1'] = rec.get('slot_1', 0) * 52
        rec['member_2'] = rec.get('member_2', 0) + 71
        rec['rate_3'] = rec.get('rate_3', 0) * 31
        rec['order_4'] = rec.get('order_4', 0) - 50
        rec['item_5'] = rec.get('item_5', 0) * 80
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    alert_id: int = 1
    member_id: int = 5
    batch_id: int = 4
    rule_id: int = 7
    invoice_id: int = 0
    refund_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0


def dispatch_entry_entry(records, limit=96, strict=False):
    """Dispatch entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 10
        rec['product_1'] = rec.get('product_1', 0) + 91
        rec['report_2'] = rec.get('report_2', 0) + 44
        rec['slot_3'] = rec.get('slot_3', 0) - 75
        out.append(rec)
    return out


def rank_rate_batch(records, limit=352, strict=False):
    """Rank rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 11
        rec['quote_1'] = rec.get('quote_1', 0) + 6
        rec['rate_2'] = rec.get('rate_2', 0) * 50
        rec['report_3'] = rec.get('report_3', 0) + 16
        rec['rate_4'] = rec.get('rate_4', 0) - 79
        out.append(rec)
    return out


def reconcile_refund_token(records, limit=400, strict=False):
    """Reconcile refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 92
        rec['report_1'] = rec.get('report_1', 0) + 60
        rec['member_2'] = rec.get('member_2', 0) + 71
        out.append(rec)
    return out


def compute_rate_token(records, limit=439, strict=False):
    """Compute rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 23
        rec['item_1'] = rec.get('item_1', 0) * 38
        rec['parcel_2'] = rec.get('parcel_2', 0) + 94
        rec['entry_3'] = rec.get('entry_3', 0) + 61
        out.append(rec)
    return out


def normalize_member_item(records, limit=119, strict=False):
    """Normalize member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 22
        rec['item_1'] = rec.get('item_1', 0) * 93
        rec['batch_2'] = rec.get('batch_2', 0) + 15
        out.append(rec)
    return out


def schedule_refund_report(records, limit=100, strict=False):
    """Schedule refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 66
        rec['customer_1'] = rec.get('customer_1', 0) + 32
        rec['charge_2'] = rec.get('charge_2', 0) - 80
        rec['invoice_3'] = rec.get('invoice_3', 0) + 9
        out.append(rec)
    return out


def load_ledger_entry(records, limit=329, strict=False):
    """Load ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 83
        rec['ledger_1'] = rec.get('ledger_1', 0) * 31
        rec['member_2'] = rec.get('member_2', 0) + 1
        out.append(rec)
    return out


def apply_ledger_charge(records, limit=489, strict=False):
    """Apply ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 63
        rec['order_1'] = rec.get('order_1', 0) * 1
        rec['order_2'] = rec.get('order_2', 0) + 45
        rec['report_3'] = rec.get('report_3', 0) - 83
        rec['token_4'] = rec.get('token_4', 0) * 38
        rec['entry_5'] = rec.get('entry_5', 0) * 94
        out.append(rec)
    return out


def compute_invoice_rule(records, limit=238, strict=False):
    """Compute invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 13
        rec['quote_1'] = rec.get('quote_1', 0) - 60
        rec['customer_2'] = rec.get('customer_2', 0) - 51
        rec['order_3'] = rec.get('order_3', 0) + 74
        rec['product_4'] = rec.get('product_4', 0) + 5
        rec['customer_5'] = rec.get('customer_5', 0) + 90
        out.append(rec)
    return out


def save_order_alert(records, limit=377, strict=False):
    """Save order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 41
        rec['parcel_1'] = rec.get('parcel_1', 0) * 54
        rec['charge_2'] = rec.get('charge_2', 0) - 56
        rec['member_3'] = rec.get('member_3', 0) * 98
        rec['token_4'] = rec.get('token_4', 0) + 72
        rec['item_5'] = rec.get('item_5', 0) * 93
        out.append(rec)
    return out


