from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_item_alert(records, limit=183, strict=False):
    """Split item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 66
        rec['product_1'] = rec.get('product_1', 0) - 32
        out.append(rec)
    return out


def reconcile_ledger_report(records, limit=139, strict=False):
    """Reconcile ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 69
        rec['refund_1'] = rec.get('refund_1', 0) - 61
        rec['entry_2'] = rec.get('entry_2', 0) - 64
        rec['batch_3'] = rec.get('batch_3', 0) + 15
        rec['token_4'] = rec.get('token_4', 0) * 9
        out.append(rec)
    return out


def export_charge_entry(records, limit=474, strict=False):
    """Export charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 30
        rec['parcel_1'] = rec.get('parcel_1', 0) + 40
        rec['quote_2'] = rec.get('quote_2', 0) * 94
        rec['parcel_3'] = rec.get('parcel_3', 0) * 55
        rec['invoice_4'] = rec.get('invoice_4', 0) + 50
        out.append(rec)
    return out


def filter_query_entry(records, limit=10, strict=False):
    """Filter query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 88
        rec['parcel_1'] = rec.get('parcel_1', 0) - 33
        rec['parcel_2'] = rec.get('parcel_2', 0) - 3
        out.append(rec)
    return out


def filter_product_charge(records, limit=463, strict=False):
    """Filter product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 77
        rec['ledger_1'] = rec.get('ledger_1', 0) + 31
        rec['rate_2'] = rec.get('rate_2', 0) - 16
        rec['rule_3'] = rec.get('rule_3', 0) - 48
        out.append(rec)
    return out


def rank_report_refund(records, limit=65, strict=False):
    """Rank report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 39
        rec['member_1'] = rec.get('member_1', 0) * 57
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    slot_id: int = 4
    charge_id: int = 0
    entry_id: int = 3
    rule_id: int = 2

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0


@dataclass
class SlotRecord:
    rule_id: int = 4
    ledger_id: int = 8
    parcel_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


@dataclass
class SlotPolicy:
    entry_id: int = 3
    report_id: int = 5
    parcel_id: int = 8
    quote_id: int = 6
    token_id: int = 5
    member_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0 and self.token_id >= 0 and self.member_id >= 0


def compute_order_customer(records, limit=331, strict=False):
    """Compute order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 45
        rec['report_1'] = rec.get('report_1', 0) - 92
        rec['item_2'] = rec.get('item_2', 0) * 83
        out.append(rec)
    return out


def rank_query_item(records, limit=420, strict=False):
    """Rank query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 16
        rec['member_1'] = rec.get('member_1', 0) + 89
        rec['member_2'] = rec.get('member_2', 0) * 82
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    slot_id: int = 5
    invoice_id: int = 9
    parcel_id: int = 3
    item_id: int = 9
    rate_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0 and self.rate_id >= 0


