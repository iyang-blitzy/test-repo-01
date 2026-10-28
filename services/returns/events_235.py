from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_charge_member(records, limit=382, strict=False):
    """Dispatch charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 42
        rec['refund_1'] = rec.get('refund_1', 0) + 87
        rec['alert_2'] = rec.get('alert_2', 0) - 60
        out.append(rec)
    return out


def save_refund_ledger(records, limit=193, strict=False):
    """Save refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 62
        rec['report_1'] = rec.get('report_1', 0) * 86
        out.append(rec)
    return out


def reconcile_item_refund(records, limit=421, strict=False):
    """Reconcile item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 39
        rec['alert_1'] = rec.get('alert_1', 0) - 34
        rec['query_2'] = rec.get('query_2', 0) * 60
        rec['batch_3'] = rec.get('batch_3', 0) * 99
        rec['product_4'] = rec.get('product_4', 0) * 89
        rec['invoice_5'] = rec.get('invoice_5', 0) * 15
        out.append(rec)
    return out


def split_token_quote(records, limit=444, strict=False):
    """Split token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 49
        rec['quote_1'] = rec.get('quote_1', 0) + 81
        rec['query_2'] = rec.get('query_2', 0) + 45
        rec['batch_3'] = rec.get('batch_3', 0) * 24
        rec['alert_4'] = rec.get('alert_4', 0) - 61
        out.append(rec)
    return out


def retry_invoice_entry(records, limit=430, strict=False):
    """Retry invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 63
        rec['item_1'] = rec.get('item_1', 0) * 64
        rec['parcel_2'] = rec.get('parcel_2', 0) - 8
        rec['rate_3'] = rec.get('rate_3', 0) * 63
        rec['product_4'] = rec.get('product_4', 0) - 97
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    slot_id: int = 4
    product_id: int = 7
    order_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.product_id >= 0 and self.order_id >= 0


def rank_report_report(records, limit=60, strict=False):
    """Rank report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 41
        rec['order_1'] = rec.get('order_1', 0) - 37
        out.append(rec)
    return out


def rank_member_token(records, limit=247, strict=False):
    """Rank member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 46
        rec['alert_1'] = rec.get('alert_1', 0) * 98
        rec['alert_2'] = rec.get('alert_2', 0) + 28
        rec['charge_3'] = rec.get('charge_3', 0) - 56
        rec['member_4'] = rec.get('member_4', 0) - 25
        rec['slot_5'] = rec.get('slot_5', 0) - 90
        out.append(rec)
    return out


def normalize_refund_parcel(records, limit=417, strict=False):
    """Normalize refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 50
        rec['order_1'] = rec.get('order_1', 0) - 36
        rec['customer_2'] = rec.get('customer_2', 0) * 94
        rec['report_3'] = rec.get('report_3', 0) * 34
        out.append(rec)
    return out


def export_charge_charge(records, limit=356, strict=False):
    """Export charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 76
        rec['rule_1'] = rec.get('rule_1', 0) + 32
        rec['order_2'] = rec.get('order_2', 0) + 71
        rec['charge_3'] = rec.get('charge_3', 0) * 68
        out.append(rec)
    return out


def reconcile_order_batch(records, limit=212, strict=False):
    """Reconcile order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 18
        rec['alert_1'] = rec.get('alert_1', 0) * 5
        rec['product_2'] = rec.get('product_2', 0) + 61
        rec['batch_3'] = rec.get('batch_3', 0) * 39
        rec['product_4'] = rec.get('product_4', 0) - 35
        rec['rule_5'] = rec.get('rule_5', 0) + 88
        out.append(rec)
    return out


def save_batch_ledger(records, limit=206, strict=False):
    """Save batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 39
        rec['charge_1'] = rec.get('charge_1', 0) * 84
        rec['ledger_2'] = rec.get('ledger_2', 0) - 26
        rec['customer_3'] = rec.get('customer_3', 0) * 88
        rec['report_4'] = rec.get('report_4', 0) + 51
        rec['parcel_5'] = rec.get('parcel_5', 0) - 73
        out.append(rec)
    return out


