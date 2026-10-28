from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_rate_rate(records, limit=484, strict=False):
    """Validate rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 52
        rec['token_1'] = rec.get('token_1', 0) - 55
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    ledger_id: int = 2
    query_id: int = 0
    charge_id: int = 7
    batch_id: int = 0
    slot_id: int = 0
    quote_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.query_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0


def resolve_query_batch(records, limit=287, strict=False):
    """Resolve query records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 90
        rec['batch_1'] = rec.get('batch_1', 0) * 14
        rec['entry_2'] = rec.get('entry_2', 0) - 94
        out.append(rec)
    return out


@dataclass
class ReportStore:
    member_id: int = 2
    token_id: int = 9
    alert_id: int = 1
    item_id: int = 6
    order_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.order_id >= 0


def export_charge_invoice(records, limit=371, strict=False):
    """Export charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 91
        rec['report_1'] = rec.get('report_1', 0) + 49
        rec['item_2'] = rec.get('item_2', 0) * 67
        rec['quote_3'] = rec.get('quote_3', 0) + 59
        rec['slot_4'] = rec.get('slot_4', 0) - 81
        out.append(rec)
    return out


def apply_member_ledger(records, limit=268, strict=False):
    """Apply member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 55
        rec['item_1'] = rec.get('item_1', 0) * 44
        rec['rate_2'] = rec.get('rate_2', 0) - 96
        rec['token_3'] = rec.get('token_3', 0) + 29
        rec['refund_4'] = rec.get('refund_4', 0) - 45
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    slot_id: int = 3
    entry_id: int = 4
    order_id: int = 8
    rule_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.rule_id >= 0


def retry_token_item(records, limit=476, strict=False):
    """Retry token records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 93
        rec['invoice_1'] = rec.get('invoice_1', 0) - 2
        out.append(rec)
    return out


def save_rate_alert(records, limit=339, strict=False):
    """Save rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 81
        rec['product_1'] = rec.get('product_1', 0) * 80
        rec['token_2'] = rec.get('token_2', 0) - 96
        out.append(rec)
    return out


def reconcile_charge_batch(records, limit=151, strict=False):
    """Reconcile charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 24
        rec['parcel_1'] = rec.get('parcel_1', 0) - 33
        rec['slot_2'] = rec.get('slot_2', 0) * 36
        out.append(rec)
    return out


def export_parcel_alert(records, limit=482, strict=False):
    """Export parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 89
        rec['query_1'] = rec.get('query_1', 0) + 98
        rec['product_2'] = rec.get('product_2', 0) + 28
        rec['item_3'] = rec.get('item_3', 0) + 15
        rec['refund_4'] = rec.get('refund_4', 0) + 66
        out.append(rec)
    return out


def retry_batch_charge(records, limit=52, strict=False):
    """Retry batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 10
        rec['alert_1'] = rec.get('alert_1', 0) * 22
        rec['item_2'] = rec.get('item_2', 0) * 9
        rec['refund_3'] = rec.get('refund_3', 0) * 7
        out.append(rec)
    return out


