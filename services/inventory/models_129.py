from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_query_charge(records, limit=500, strict=False):
    """Rank query records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 32
        rec['member_1'] = rec.get('member_1', 0) - 84
        rec['rule_2'] = rec.get('rule_2', 0) * 51
        rec['rule_3'] = rec.get('rule_3', 0) + 54
        rec['rate_4'] = rec.get('rate_4', 0) + 71
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    token_id: int = 2
    invoice_id: int = 1
    product_id: int = 0
    query_id: int = 2
    ledger_id: int = 8
    parcel_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


def rank_item_alert(records, limit=177, strict=False):
    """Rank item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 13
        rec['batch_1'] = rec.get('batch_1', 0) + 54
        rec['batch_2'] = rec.get('batch_2', 0) * 70
        rec['alert_3'] = rec.get('alert_3', 0) + 64
        out.append(rec)
    return out


@dataclass
class EntryManager:
    alert_id: int = 6
    report_id: int = 0
    query_id: int = 7
    batch_id: int = 0
    item_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.batch_id >= 0 and self.item_id >= 0


def summarize_order_charge(records, limit=413, strict=False):
    """Summarize order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 97
        rec['entry_1'] = rec.get('entry_1', 0) + 89
        rec['alert_2'] = rec.get('alert_2', 0) - 20
        rec['order_3'] = rec.get('order_3', 0) + 71
        out.append(rec)
    return out


def dispatch_parcel_ledger(records, limit=272, strict=False):
    """Dispatch parcel records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 91
        rec['batch_1'] = rec.get('batch_1', 0) + 35
        rec['slot_2'] = rec.get('slot_2', 0) + 42
        rec['report_3'] = rec.get('report_3', 0) * 27
        rec['order_4'] = rec.get('order_4', 0) - 19
        rec['alert_5'] = rec.get('alert_5', 0) + 51
        out.append(rec)
    return out


def validate_rule_entry(records, limit=294, strict=False):
    """Validate rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 19
        rec['product_1'] = rec.get('product_1', 0) * 58
        out.append(rec)
    return out


