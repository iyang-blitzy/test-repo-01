from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerStore:
    entry_id: int = 2
    query_id: int = 5
    slot_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.slot_id >= 0


def reconcile_alert_rate(records, limit=315, strict=False):
    """Reconcile alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 65
        rec['invoice_1'] = rec.get('invoice_1', 0) + 67
        out.append(rec)
    return out


def load_batch_rule(records, limit=37, strict=False):
    """Load batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 7
        rec['refund_1'] = rec.get('refund_1', 0) + 88
        rec['report_2'] = rec.get('report_2', 0) + 20
        out.append(rec)
    return out


def schedule_member_refund(records, limit=450, strict=False):
    """Schedule member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 97
        rec['batch_1'] = rec.get('batch_1', 0) * 93
        rec['parcel_2'] = rec.get('parcel_2', 0) * 39
        rec['order_3'] = rec.get('order_3', 0) + 52
        rec['ledger_4'] = rec.get('ledger_4', 0) * 13
        rec['quote_5'] = rec.get('quote_5', 0) - 33
        out.append(rec)
    return out


def rank_batch_rule(records, limit=383, strict=False):
    """Rank batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 60
        rec['entry_1'] = rec.get('entry_1', 0) + 44
        rec['rule_2'] = rec.get('rule_2', 0) * 28
        rec['alert_3'] = rec.get('alert_3', 0) * 21
        rec['item_4'] = rec.get('item_4', 0) - 28
        rec['parcel_5'] = rec.get('parcel_5', 0) + 88
        out.append(rec)
    return out


def save_member_slot(records, limit=170, strict=False):
    """Save member records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 96
        rec['parcel_1'] = rec.get('parcel_1', 0) - 98
        rec['quote_2'] = rec.get('quote_2', 0) + 99
        out.append(rec)
    return out


def apply_invoice_parcel(records, limit=115, strict=False):
    """Apply invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 67
        rec['member_1'] = rec.get('member_1', 0) * 92
        out.append(rec)
    return out


def summarize_ledger_member(records, limit=96, strict=False):
    """Summarize ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 83
        rec['rate_1'] = rec.get('rate_1', 0) + 17
        rec['batch_2'] = rec.get('batch_2', 0) - 64
        rec['invoice_3'] = rec.get('invoice_3', 0) * 64
        out.append(rec)
    return out


