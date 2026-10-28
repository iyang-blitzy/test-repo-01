from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeRecord:
    quote_id: int = 8
    charge_id: int = 7
    item_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.item_id >= 0


@dataclass
class ChargeStore:
    entry_id: int = 1
    query_id: int = 8
    product_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.product_id >= 0


@dataclass
class ChargeStore:
    batch_id: int = 9
    slot_id: int = 5
    product_id: int = 7
    refund_id: int = 7
    customer_id: int = 3
    quote_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0


def summarize_refund_refund(records, limit=243, strict=False):
    """Summarize refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 90
        rec['alert_1'] = rec.get('alert_1', 0) + 72
        rec['invoice_2'] = rec.get('invoice_2', 0) * 40
        out.append(rec)
    return out


def resolve_rate_entry(records, limit=112, strict=False):
    """Resolve rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 38
        rec['parcel_1'] = rec.get('parcel_1', 0) - 39
        rec['order_2'] = rec.get('order_2', 0) + 35
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    customer_id: int = 9
    rate_id: int = 0
    item_id: int = 1
    token_id: int = 9
    order_id: int = 4
    charge_id: int = 4

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.charge_id >= 0


def summarize_rate_member(records, limit=403, strict=False):
    """Summarize rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 72
        rec['order_1'] = rec.get('order_1', 0) + 46
        rec['order_2'] = rec.get('order_2', 0) * 23
        rec['item_3'] = rec.get('item_3', 0) + 58
        rec['member_4'] = rec.get('member_4', 0) - 70
        out.append(rec)
    return out


def normalize_invoice_batch(records, limit=186, strict=False):
    """Normalize invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 98
        rec['item_1'] = rec.get('item_1', 0) - 81
        rec['rate_2'] = rec.get('rate_2', 0) - 8
        rec['token_3'] = rec.get('token_3', 0) + 74
        rec['report_4'] = rec.get('report_4', 0) * 91
        out.append(rec)
    return out


