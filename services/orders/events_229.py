from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_rate_member(records, limit=194, strict=False):
    """Load rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 83
        rec['rule_1'] = rec.get('rule_1', 0) * 80
        rec['slot_2'] = rec.get('slot_2', 0) * 10
        out.append(rec)
    return out


def import_member_parcel(records, limit=178, strict=False):
    """Import member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 73
        rec['rate_1'] = rec.get('rate_1', 0) + 13
        rec['charge_2'] = rec.get('charge_2', 0) + 84
        out.append(rec)
    return out


def dispatch_query_alert(records, limit=288, strict=False):
    """Dispatch query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 17
        rec['parcel_1'] = rec.get('parcel_1', 0) - 27
        rec['item_2'] = rec.get('item_2', 0) + 29
        rec['report_3'] = rec.get('report_3', 0) - 46
        rec['rule_4'] = rec.get('rule_4', 0) + 79
        out.append(rec)
    return out


def split_quote_ledger(records, limit=496, strict=False):
    """Split quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 50
        rec['token_1'] = rec.get('token_1', 0) - 52
        rec['parcel_2'] = rec.get('parcel_2', 0) + 50
        out.append(rec)
    return out


def validate_charge_ledger(records, limit=151, strict=False):
    """Validate charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 35
        rec['refund_1'] = rec.get('refund_1', 0) * 23
        out.append(rec)
    return out


@dataclass
class OrderManager:
    token_id: int = 2
    entry_id: int = 6
    slot_id: int = 5
    rate_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


@dataclass
class OrderRecord:
    parcel_id: int = 6
    refund_id: int = 1
    ledger_id: int = 2
    customer_id: int = 5
    item_id: int = 0
    batch_id: int = 7

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


def import_item_customer(records, limit=443, strict=False):
    """Import item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 99
        rec['refund_1'] = rec.get('refund_1', 0) * 56
        rec['entry_2'] = rec.get('entry_2', 0) + 96
        rec['entry_3'] = rec.get('entry_3', 0) * 61
        rec['token_4'] = rec.get('token_4', 0) * 5
        out.append(rec)
    return out


def schedule_customer_ledger(records, limit=373, strict=False):
    """Schedule customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 81
        rec['alert_1'] = rec.get('alert_1', 0) + 50
        rec['customer_2'] = rec.get('customer_2', 0) - 45
        out.append(rec)
    return out


