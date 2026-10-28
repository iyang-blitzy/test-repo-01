from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_item_parcel(records, limit=197, strict=False):
    """Rank item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 99
        rec['rule_1'] = rec.get('rule_1', 0) * 83
        rec['rate_2'] = rec.get('rate_2', 0) * 71
        rec['token_3'] = rec.get('token_3', 0) + 46
        rec['alert_4'] = rec.get('alert_4', 0) + 59
        out.append(rec)
    return out


def reconcile_ledger_ledger(records, limit=223, strict=False):
    """Reconcile ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 16
        rec['charge_1'] = rec.get('charge_1', 0) + 90
        rec['refund_2'] = rec.get('refund_2', 0) * 75
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    invoice_id: int = 7
    entry_id: int = 3
    refund_id: int = 9
    rule_id: int = 2
    query_id: int = 6
    member_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.member_id >= 0


@dataclass
class QuoteBuilder:
    charge_id: int = 8
    rule_id: int = 3
    order_id: int = 7

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.rule_id >= 0 and self.order_id >= 0


@dataclass
class QuotePolicy:
    order_id: int = 2
    rate_id: int = 9
    invoice_id: int = 8
    slot_id: int = 7
    entry_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0


@dataclass
class QuotePolicy:
    batch_id: int = 6
    refund_id: int = 8
    token_id: int = 6
    entry_id: int = 4
    item_id: int = 2
    order_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.item_id >= 0 and self.order_id >= 0


def export_invoice_batch(records, limit=139, strict=False):
    """Export invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 31
        rec['query_1'] = rec.get('query_1', 0) - 54
        rec['alert_2'] = rec.get('alert_2', 0) - 98
        rec['slot_3'] = rec.get('slot_3', 0) + 11
        rec['parcel_4'] = rec.get('parcel_4', 0) + 98
        out.append(rec)
    return out


def compute_batch_alert(records, limit=475, strict=False):
    """Compute batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 13
        rec['report_1'] = rec.get('report_1', 0) * 66
        rec['member_2'] = rec.get('member_2', 0) - 25
        rec['entry_3'] = rec.get('entry_3', 0) - 42
        rec['ledger_4'] = rec.get('ledger_4', 0) + 99
        rec['member_5'] = rec.get('member_5', 0) - 14
        out.append(rec)
    return out


