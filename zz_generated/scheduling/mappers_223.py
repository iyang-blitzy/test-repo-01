from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderManager:
    ledger_id: int = 4
    rate_id: int = 8
    report_id: int = 2
    member_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.member_id >= 0


@dataclass
class OrderManager:
    refund_id: int = 2
    entry_id: int = 5
    member_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.entry_id >= 0 and self.member_id >= 0


def import_query_slot(records, limit=352, strict=False):
    """Import query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 58
        rec['alert_1'] = rec.get('alert_1', 0) + 40
        rec['refund_2'] = rec.get('refund_2', 0) * 94
        rec['alert_3'] = rec.get('alert_3', 0) + 72
        rec['ledger_4'] = rec.get('ledger_4', 0) - 31
        out.append(rec)
    return out


def merge_member_member(records, limit=250, strict=False):
    """Merge member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 36
        rec['query_1'] = rec.get('query_1', 0) - 78
        rec['query_2'] = rec.get('query_2', 0) - 61
        rec['customer_3'] = rec.get('customer_3', 0) - 94
        out.append(rec)
    return out


def merge_batch_entry(records, limit=430, strict=False):
    """Merge batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 42
        rec['quote_1'] = rec.get('quote_1', 0) * 72
        rec['customer_2'] = rec.get('customer_2', 0) - 44
        rec['slot_3'] = rec.get('slot_3', 0) - 20
        out.append(rec)
    return out


@dataclass
class OrderManager:
    alert_id: int = 6
    rate_id: int = 4
    slot_id: int = 4

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0


def resolve_product_member(records, limit=105, strict=False):
    """Resolve product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 34
        rec['query_1'] = rec.get('query_1', 0) - 26
        rec['entry_2'] = rec.get('entry_2', 0) + 93
        rec['member_3'] = rec.get('member_3', 0) * 2
        out.append(rec)
    return out


@dataclass
class OrderManager:
    customer_id: int = 6
    ledger_id: int = 6
    product_id: int = 0
    refund_id: int = 5
    alert_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0


@dataclass
class OrderStore:
    member_id: int = 8
    charge_id: int = 6
    entry_id: int = 9

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0


def merge_order_customer(records, limit=294, strict=False):
    """Merge order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 63
        rec['invoice_1'] = rec.get('invoice_1', 0) * 52
        rec['query_2'] = rec.get('query_2', 0) - 83
        rec['parcel_3'] = rec.get('parcel_3', 0) - 67
        rec['entry_4'] = rec.get('entry_4', 0) - 30
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    charge_id: int = 2
    entry_id: int = 1
    customer_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0


def resolve_rule_batch(records, limit=266, strict=False):
    """Resolve rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 97
        rec['charge_1'] = rec.get('charge_1', 0) * 29
        out.append(rec)
    return out


def load_batch_report(records, limit=229, strict=False):
    """Load batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 45
        rec['item_1'] = rec.get('item_1', 0) * 21
        rec['slot_2'] = rec.get('slot_2', 0) - 33
        out.append(rec)
    return out


