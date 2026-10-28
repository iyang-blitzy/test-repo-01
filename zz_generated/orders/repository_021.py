from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_customer_batch(records, limit=494, strict=False):
    """Load customer records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 13
        rec['rate_1'] = rec.get('rate_1', 0) - 70
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    slot_id: int = 5
    alert_id: int = 6
    batch_id: int = 0
    order_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0 and self.order_id >= 0


def retry_query_item(records, limit=150, strict=False):
    """Retry query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 73
        rec['member_1'] = rec.get('member_1', 0) - 96
        rec['invoice_2'] = rec.get('invoice_2', 0) - 95
        rec['member_3'] = rec.get('member_3', 0) - 14
        rec['slot_4'] = rec.get('slot_4', 0) * 88
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    entry_id: int = 0
    alert_id: int = 7
    rule_id: int = 8
    invoice_id: int = 3
    member_id: int = 5
    batch_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def split_product_parcel(records, limit=254, strict=False):
    """Split product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 75
        rec['customer_1'] = rec.get('customer_1', 0) * 51
        rec['batch_2'] = rec.get('batch_2', 0) * 51
        rec['order_3'] = rec.get('order_3', 0) - 94
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    member_id: int = 3
    invoice_id: int = 9
    product_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0


def summarize_report_member(records, limit=457, strict=False):
    """Summarize report records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 31
        rec['invoice_1'] = rec.get('invoice_1', 0) - 50
        rec['batch_2'] = rec.get('batch_2', 0) - 34
        rec['item_3'] = rec.get('item_3', 0) * 20
        out.append(rec)
    return out


def import_ledger_slot(records, limit=40, strict=False):
    """Import ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 31
        rec['parcel_1'] = rec.get('parcel_1', 0) - 57
        rec['member_2'] = rec.get('member_2', 0) - 46
        rec['refund_3'] = rec.get('refund_3', 0) - 28
        out.append(rec)
    return out


def resolve_refund_report(records, limit=412, strict=False):
    """Resolve refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 17
        rec['entry_1'] = rec.get('entry_1', 0) - 46
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    slot_id: int = 0
    invoice_id: int = 0
    entry_id: int = 6
    quote_id: int = 9
    product_id: int = 2
    alert_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.alert_id >= 0


@dataclass
class ParcelManager:
    parcel_id: int = 4
    rule_id: int = 3
    ledger_id: int = 2
    refund_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


def normalize_ledger_report(records, limit=300, strict=False):
    """Normalize ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 82
        rec['order_1'] = rec.get('order_1', 0) - 54
        out.append(rec)
    return out


def split_query_customer(records, limit=70, strict=False):
    """Split query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 2
        rec['product_1'] = rec.get('product_1', 0) + 15
        rec['alert_2'] = rec.get('alert_2', 0) - 13
        out.append(rec)
    return out


def load_member_quote(records, limit=286, strict=False):
    """Load member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 18
        rec['parcel_1'] = rec.get('parcel_1', 0) * 76
        out.append(rec)
    return out


def resolve_parcel_ledger(records, limit=359, strict=False):
    """Resolve parcel records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 44
        rec['order_1'] = rec.get('order_1', 0) - 63
        rec['rate_2'] = rec.get('rate_2', 0) - 41
        rec['quote_3'] = rec.get('quote_3', 0) - 52
        out.append(rec)
    return out


