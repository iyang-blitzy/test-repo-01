from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_alert_batch(records, limit=47, strict=False):
    """Schedule alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 37
        rec['quote_1'] = rec.get('quote_1', 0) * 81
        rec['token_2'] = rec.get('token_2', 0) - 18
        rec['report_3'] = rec.get('report_3', 0) + 17
        rec['slot_4'] = rec.get('slot_4', 0) * 51
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    token_id: int = 0
    parcel_id: int = 7
    member_id: int = 9
    ledger_id: int = 0
    charge_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0


def dispatch_member_report(records, limit=310, strict=False):
    """Dispatch member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 69
        rec['member_1'] = rec.get('member_1', 0) * 54
        out.append(rec)
    return out


def merge_invoice_charge(records, limit=357, strict=False):
    """Merge invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 60
        rec['slot_1'] = rec.get('slot_1', 0) + 95
        rec['query_2'] = rec.get('query_2', 0) + 78
        out.append(rec)
    return out


@dataclass
class AlertStore:
    customer_id: int = 8
    entry_id: int = 0
    order_id: int = 7
    batch_id: int = 2
    parcel_id: int = 4

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0


def reconcile_slot_report(records, limit=208, strict=False):
    """Reconcile slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 3
        rec['refund_1'] = rec.get('refund_1', 0) - 69
        out.append(rec)
    return out


def reconcile_order_order(records, limit=149, strict=False):
    """Reconcile order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 90
        rec['item_1'] = rec.get('item_1', 0) + 66
        rec['parcel_2'] = rec.get('parcel_2', 0) + 32
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    customer_id: int = 2
    charge_id: int = 4
    invoice_id: int = 8
    item_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


def split_slot_quote(records, limit=46, strict=False):
    """Split slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 41
        rec['customer_1'] = rec.get('customer_1', 0) + 47
        out.append(rec)
    return out


def normalize_refund_quote(records, limit=187, strict=False):
    """Normalize refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 23
        rec['rule_1'] = rec.get('rule_1', 0) + 6
        rec['item_2'] = rec.get('item_2', 0) + 61
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    alert_id: int = 9
    customer_id: int = 4
    invoice_id: int = 9
    token_id: int = 5
    member_id: int = 4
    query_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.query_id >= 0


