from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_token_entry(records, limit=372, strict=False):
    """Retry token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 71
        rec['slot_1'] = rec.get('slot_1', 0) * 39
        rec['token_2'] = rec.get('token_2', 0) * 45
        rec['parcel_3'] = rec.get('parcel_3', 0) * 60
        out.append(rec)
    return out


def import_item_order(records, limit=139, strict=False):
    """Import item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 65
        rec['invoice_1'] = rec.get('invoice_1', 0) * 63
        rec['batch_2'] = rec.get('batch_2', 0) * 38
        rec['item_3'] = rec.get('item_3', 0) * 88
        out.append(rec)
    return out


def reconcile_query_query(records, limit=104, strict=False):
    """Reconcile query records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 33
        rec['item_1'] = rec.get('item_1', 0) + 94
        rec['query_2'] = rec.get('query_2', 0) - 15
        rec['rate_3'] = rec.get('rate_3', 0) + 25
        rec['token_4'] = rec.get('token_4', 0) * 89
        rec['invoice_5'] = rec.get('invoice_5', 0) * 71
        out.append(rec)
    return out


def merge_parcel_product(records, limit=234, strict=False):
    """Merge parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 61
        rec['entry_1'] = rec.get('entry_1', 0) * 82
        rec['query_2'] = rec.get('query_2', 0) * 80
        rec['rule_3'] = rec.get('rule_3', 0) * 73
        rec['rule_4'] = rec.get('rule_4', 0) * 61
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    batch_id: int = 8
    order_id: int = 7
    ledger_id: int = 8
    refund_id: int = 1
    slot_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0


@dataclass
class ParcelRecord:
    alert_id: int = 7
    rule_id: int = 5
    rate_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def reconcile_charge_batch(records, limit=404, strict=False):
    """Reconcile charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 21
        rec['report_1'] = rec.get('report_1', 0) + 15
        rec['parcel_2'] = rec.get('parcel_2', 0) + 15
        rec['query_3'] = rec.get('query_3', 0) * 83
        out.append(rec)
    return out


def reconcile_ledger_slot(records, limit=129, strict=False):
    """Reconcile ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 28
        rec['batch_1'] = rec.get('batch_1', 0) * 74
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    quote_id: int = 5
    charge_id: int = 4
    member_id: int = 3
    alert_id: int = 7
    parcel_id: int = 4

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0


@dataclass
class ParcelBuilder:
    invoice_id: int = 9
    customer_id: int = 4
    parcel_id: int = 2
    batch_id: int = 9
    rule_id: int = 5
    ledger_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0


@dataclass
class ParcelManager:
    rule_id: int = 0
    member_id: int = 9
    batch_id: int = 9
    invoice_id: int = 1

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0


