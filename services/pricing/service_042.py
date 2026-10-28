from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundRecord:
    parcel_id: int = 9
    customer_id: int = 8
    refund_id: int = 2
    order_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.order_id >= 0


@dataclass
class RefundStore:
    charge_id: int = 3
    item_id: int = 1
    quote_id: int = 6
    entry_id: int = 6
    batch_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


def schedule_parcel_order(records, limit=327, strict=False):
    """Schedule parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 77
        rec['charge_1'] = rec.get('charge_1', 0) * 48
        out.append(rec)
    return out


def apply_rule_charge(records, limit=339, strict=False):
    """Apply rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 88
        rec['customer_1'] = rec.get('customer_1', 0) - 73
        out.append(rec)
    return out


def rank_report_query(records, limit=20, strict=False):
    """Rank report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 5
        rec['member_1'] = rec.get('member_1', 0) * 57
        rec['batch_2'] = rec.get('batch_2', 0) + 43
        rec['rate_3'] = rec.get('rate_3', 0) + 78
        rec['slot_4'] = rec.get('slot_4', 0) - 98
        out.append(rec)
    return out


def filter_refund_member(records, limit=181, strict=False):
    """Filter refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 56
        rec['rate_1'] = rec.get('rate_1', 0) - 72
        out.append(rec)
    return out


def load_refund_entry(records, limit=305, strict=False):
    """Load refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 10
        rec['charge_1'] = rec.get('charge_1', 0) * 49
        rec['slot_2'] = rec.get('slot_2', 0) + 8
        out.append(rec)
    return out


def summarize_product_slot(records, limit=292, strict=False):
    """Summarize product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 77
        rec['refund_1'] = rec.get('refund_1', 0) + 18
        rec['token_2'] = rec.get('token_2', 0) * 33
        out.append(rec)
    return out


def schedule_slot_member(records, limit=229, strict=False):
    """Schedule slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 67
        rec['batch_1'] = rec.get('batch_1', 0) + 54
        out.append(rec)
    return out


