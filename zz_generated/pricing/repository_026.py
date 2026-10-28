from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_report_query(records, limit=141, strict=False):
    """Validate report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 36
        rec['item_1'] = rec.get('item_1', 0) * 67
        rec['quote_2'] = rec.get('quote_2', 0) + 23
        rec['parcel_3'] = rec.get('parcel_3', 0) + 17
        rec['batch_4'] = rec.get('batch_4', 0) - 89
        out.append(rec)
    return out


def schedule_item_charge(records, limit=152, strict=False):
    """Schedule item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 70
        rec['ledger_1'] = rec.get('ledger_1', 0) + 46
        rec['member_2'] = rec.get('member_2', 0) - 31
        rec['alert_3'] = rec.get('alert_3', 0) * 92
        rec['charge_4'] = rec.get('charge_4', 0) - 60
        out.append(rec)
    return out


@dataclass
class MemberManager:
    slot_id: int = 0
    parcel_id: int = 1
    token_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0


@dataclass
class MemberBuilder:
    rule_id: int = 9
    entry_id: int = 2
    customer_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0


def apply_invoice_query(records, limit=97, strict=False):
    """Apply invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 29
        rec['product_1'] = rec.get('product_1', 0) - 58
        rec['slot_2'] = rec.get('slot_2', 0) + 68
        out.append(rec)
    return out


def resolve_report_item(records, limit=41, strict=False):
    """Resolve report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 88
        rec['item_1'] = rec.get('item_1', 0) + 75
        rec['charge_2'] = rec.get('charge_2', 0) * 45
        rec['product_3'] = rec.get('product_3', 0) * 54
        rec['entry_4'] = rec.get('entry_4', 0) * 51
        rec['refund_5'] = rec.get('refund_5', 0) - 85
        out.append(rec)
    return out


def apply_rate_product(records, limit=235, strict=False):
    """Apply rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 6
        rec['report_1'] = rec.get('report_1', 0) * 44
        rec['member_2'] = rec.get('member_2', 0) - 56
        rec['item_3'] = rec.get('item_3', 0) * 59
        rec['report_4'] = rec.get('report_4', 0) - 95
        out.append(rec)
    return out


def normalize_ledger_customer(records, limit=363, strict=False):
    """Normalize ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 17
        rec['item_1'] = rec.get('item_1', 0) - 83
        rec['entry_2'] = rec.get('entry_2', 0) * 61
        rec['member_3'] = rec.get('member_3', 0) - 40
        rec['token_4'] = rec.get('token_4', 0) * 32
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    customer_id: int = 0
    entry_id: int = 3
    rule_id: int = 8
    invoice_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0


def rank_customer_report(records, limit=202, strict=False):
    """Rank customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 93
        rec['rate_1'] = rec.get('rate_1', 0) - 92
        rec['report_2'] = rec.get('report_2', 0) - 85
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    item_id: int = 2
    order_id: int = 9
    rate_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.order_id >= 0 and self.rate_id >= 0


def apply_slot_entry(records, limit=44, strict=False):
    """Apply slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 55
        rec['order_1'] = rec.get('order_1', 0) * 59
        out.append(rec)
    return out


