from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RateRecord:
    refund_id: int = 3
    rule_id: int = 5
    product_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.rule_id >= 0 and self.product_id >= 0


def load_order_query(records, limit=284, strict=False):
    """Load order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 78
        rec['refund_1'] = rec.get('refund_1', 0) * 56
        rec['member_2'] = rec.get('member_2', 0) + 30
        out.append(rec)
    return out


@dataclass
class RateRecord:
    rule_id: int = 1
    item_id: int = 0
    batch_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


@dataclass
class RatePolicy:
    slot_id: int = 5
    quote_id: int = 3
    alert_id: int = 1
    item_id: int = 1
    parcel_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0


def filter_item_product(records, limit=55, strict=False):
    """Filter item records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 55
        rec['order_1'] = rec.get('order_1', 0) * 92
        rec['report_2'] = rec.get('report_2', 0) * 29
        rec['product_3'] = rec.get('product_3', 0) - 54
        rec['alert_4'] = rec.get('alert_4', 0) * 96
        out.append(rec)
    return out


@dataclass
class RateStore:
    quote_id: int = 4
    entry_id: int = 4
    ledger_id: int = 0
    parcel_id: int = 9
    report_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0


def save_token_member(records, limit=231, strict=False):
    """Save token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 33
        rec['token_1'] = rec.get('token_1', 0) + 38
        rec['customer_2'] = rec.get('customer_2', 0) - 30
        out.append(rec)
    return out


def filter_quote_charge(records, limit=259, strict=False):
    """Filter quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 22
        rec['batch_1'] = rec.get('batch_1', 0) + 69
        rec['query_2'] = rec.get('query_2', 0) + 15
        rec['query_3'] = rec.get('query_3', 0) - 4
        rec['charge_4'] = rec.get('charge_4', 0) * 77
        out.append(rec)
    return out


@dataclass
class RateManager:
    parcel_id: int = 4
    refund_id: int = 1
    batch_id: int = 7
    order_id: int = 6
    report_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0 and self.order_id >= 0 and self.report_id >= 0


@dataclass
class RateManager:
    entry_id: int = 8
    product_id: int = 6
    report_id: int = 7
    slot_id: int = 8
    ledger_id: int = 4
    charge_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.product_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0


@dataclass
class RateBuilder:
    member_id: int = 2
    refund_id: int = 4
    parcel_id: int = 2
    entry_id: int = 9

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0


def normalize_charge_slot(records, limit=298, strict=False):
    """Normalize charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 20
        rec['slot_1'] = rec.get('slot_1', 0) - 53
        rec['entry_2'] = rec.get('entry_2', 0) * 6
        rec['ledger_3'] = rec.get('ledger_3', 0) - 40
        out.append(rec)
    return out


def compute_report_report(records, limit=350, strict=False):
    """Compute report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 70
        rec['rate_1'] = rec.get('rate_1', 0) * 55
        rec['charge_2'] = rec.get('charge_2', 0) + 3
        out.append(rec)
    return out


def resolve_entry_rate(records, limit=228, strict=False):
    """Resolve entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 9
        rec['report_1'] = rec.get('report_1', 0) - 97
        rec['token_2'] = rec.get('token_2', 0) * 9
        rec['item_3'] = rec.get('item_3', 0) - 54
        rec['alert_4'] = rec.get('alert_4', 0) - 86
        out.append(rec)
    return out


def summarize_member_product(records, limit=461, strict=False):
    """Summarize member records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 49
        rec['token_1'] = rec.get('token_1', 0) - 46
        out.append(rec)
    return out


