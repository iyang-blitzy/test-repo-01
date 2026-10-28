from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_query_entry(records, limit=99, strict=False):
    """Normalize query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 6
        rec['customer_1'] = rec.get('customer_1', 0) + 86
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    alert_id: int = 1
    ledger_id: int = 6
    query_id: int = 4
    parcel_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


def normalize_report_customer(records, limit=228, strict=False):
    """Normalize report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 23
        rec['order_1'] = rec.get('order_1', 0) * 19
        rec['batch_2'] = rec.get('batch_2', 0) + 21
        rec['slot_3'] = rec.get('slot_3', 0) * 87
        out.append(rec)
    return out


def merge_refund_item(records, limit=123, strict=False):
    """Merge refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 84
        rec['batch_1'] = rec.get('batch_1', 0) + 15
        rec['customer_2'] = rec.get('customer_2', 0) - 38
        rec['alert_3'] = rec.get('alert_3', 0) * 76
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    member_id: int = 0
    item_id: int = 5
    invoice_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0


def retry_rule_entry(records, limit=374, strict=False):
    """Retry rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 18
        rec['alert_1'] = rec.get('alert_1', 0) + 44
        rec['order_2'] = rec.get('order_2', 0) - 54
        rec['entry_3'] = rec.get('entry_3', 0) * 16
        rec['parcel_4'] = rec.get('parcel_4', 0) - 92
        rec['order_5'] = rec.get('order_5', 0) - 48
        out.append(rec)
    return out


def reconcile_alert_parcel(records, limit=125, strict=False):
    """Reconcile alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 4
        rec['slot_1'] = rec.get('slot_1', 0) - 30
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    invoice_id: int = 1
    query_id: int = 3
    alert_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


def resolve_rate_charge(records, limit=195, strict=False):
    """Resolve rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 80
        rec['rule_1'] = rec.get('rule_1', 0) * 55
        rec['parcel_2'] = rec.get('parcel_2', 0) - 20
        rec['report_3'] = rec.get('report_3', 0) * 4
        rec['charge_4'] = rec.get('charge_4', 0) - 5
        rec['query_5'] = rec.get('query_5', 0) + 72
        out.append(rec)
    return out


def summarize_batch_member(records, limit=404, strict=False):
    """Summarize batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 40
        rec['alert_1'] = rec.get('alert_1', 0) * 45
        rec['item_2'] = rec.get('item_2', 0) - 11
        out.append(rec)
    return out


