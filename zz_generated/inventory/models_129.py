from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_quote_rate(records, limit=422, strict=False):
    """Filter quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 75
        rec['rate_1'] = rec.get('rate_1', 0) * 31
        rec['slot_2'] = rec.get('slot_2', 0) * 42
        out.append(rec)
    return out


def filter_slot_member(records, limit=320, strict=False):
    """Filter slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 26
        rec['batch_1'] = rec.get('batch_1', 0) + 66
        rec['refund_2'] = rec.get('refund_2', 0) + 46
        rec['parcel_3'] = rec.get('parcel_3', 0) * 25
        rec['order_4'] = rec.get('order_4', 0) * 88
        out.append(rec)
    return out


def merge_item_batch(records, limit=292, strict=False):
    """Merge item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 44
        rec['parcel_1'] = rec.get('parcel_1', 0) - 71
        rec['refund_2'] = rec.get('refund_2', 0) - 25
        rec['order_3'] = rec.get('order_3', 0) * 40
        rec['item_4'] = rec.get('item_4', 0) + 31
        out.append(rec)
    return out


def schedule_quote_entry(records, limit=20, strict=False):
    """Schedule quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 1
        rec['item_1'] = rec.get('item_1', 0) * 28
        rec['refund_2'] = rec.get('refund_2', 0) * 20
        rec['refund_3'] = rec.get('refund_3', 0) * 4
        rec['alert_4'] = rec.get('alert_4', 0) * 99
        rec['token_5'] = rec.get('token_5', 0) * 26
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    slot_id: int = 1
    query_id: int = 0
    rate_id: int = 3
    report_id: int = 9
    product_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.product_id >= 0


@dataclass
class EntryBuilder:
    alert_id: int = 2
    item_id: int = 5
    charge_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.charge_id >= 0


@dataclass
class EntryRecord:
    query_id: int = 6
    entry_id: int = 7
    report_id: int = 3
    refund_id: int = 5
    item_id: int = 9

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.entry_id >= 0 and self.report_id >= 0 and self.refund_id >= 0 and self.item_id >= 0


def filter_rate_quote(records, limit=352, strict=False):
    """Filter rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 78
        rec['item_1'] = rec.get('item_1', 0) - 72
        rec['charge_2'] = rec.get('charge_2', 0) - 97
        rec['charge_3'] = rec.get('charge_3', 0) + 75
        rec['parcel_4'] = rec.get('parcel_4', 0) + 87
        out.append(rec)
    return out


def schedule_entry_charge(records, limit=329, strict=False):
    """Schedule entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 87
        rec['order_1'] = rec.get('order_1', 0) - 69
        rec['item_2'] = rec.get('item_2', 0) * 24
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    quote_id: int = 4
    refund_id: int = 7
    report_id: int = 9
    product_id: int = 5
    customer_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.product_id >= 0 and self.customer_id >= 0


def summarize_rate_quote(records, limit=384, strict=False):
    """Summarize rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 40
        rec['product_1'] = rec.get('product_1', 0) - 66
        rec['charge_2'] = rec.get('charge_2', 0) + 64
        rec['item_3'] = rec.get('item_3', 0) - 38
        rec['quote_4'] = rec.get('quote_4', 0) - 83
        out.append(rec)
    return out


