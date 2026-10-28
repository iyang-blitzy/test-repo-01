from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryStore:
    item_id: int = 2
    member_id: int = 0
    customer_id: int = 2
    token_id: int = 1
    rate_id: int = 9
    charge_id: int = 0

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


def retry_report_batch(records, limit=498, strict=False):
    """Retry report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 8
        rec['parcel_1'] = rec.get('parcel_1', 0) * 65
        rec['batch_2'] = rec.get('batch_2', 0) + 36
        rec['slot_3'] = rec.get('slot_3', 0) * 8
        rec['rate_4'] = rec.get('rate_4', 0) + 92
        rec['quote_5'] = rec.get('quote_5', 0) - 20
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    refund_id: int = 6
    quote_id: int = 2
    order_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.quote_id >= 0 and self.order_id >= 0


@dataclass
class EntryBuilder:
    customer_id: int = 8
    parcel_id: int = 0
    batch_id: int = 0
    invoice_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0


@dataclass
class EntryManager:
    entry_id: int = 8
    customer_id: int = 0
    query_id: int = 6
    slot_id: int = 4
    charge_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.customer_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


def split_slot_query(records, limit=109, strict=False):
    """Split slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 2
        rec['order_1'] = rec.get('order_1', 0) + 76
        rec['entry_2'] = rec.get('entry_2', 0) + 12
        rec['rule_3'] = rec.get('rule_3', 0) - 48
        out.append(rec)
    return out


def merge_entry_slot(records, limit=28, strict=False):
    """Merge entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 16
        rec['refund_1'] = rec.get('refund_1', 0) - 76
        rec['report_2'] = rec.get('report_2', 0) - 18
        rec['order_3'] = rec.get('order_3', 0) - 72
        rec['alert_4'] = rec.get('alert_4', 0) + 39
        rec['token_5'] = rec.get('token_5', 0) - 69
        out.append(rec)
    return out


def split_query_charge(records, limit=492, strict=False):
    """Split query records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 2
        rec['product_1'] = rec.get('product_1', 0) - 72
        out.append(rec)
    return out


@dataclass
class EntryManager:
    slot_id: int = 1
    member_id: int = 0
    customer_id: int = 5
    charge_id: int = 0
    token_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.token_id >= 0


@dataclass
class EntryRecord:
    charge_id: int = 4
    batch_id: int = 2
    customer_id: int = 8
    token_id: int = 9
    refund_id: int = 3
    entry_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0


