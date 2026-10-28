from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertStore:
    member_id: int = 2
    batch_id: int = 7
    charge_id: int = 6
    rate_id: int = 6
    ledger_id: int = 1
    order_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


def reconcile_rule_parcel(records, limit=420, strict=False):
    """Reconcile rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 74
        rec['token_1'] = rec.get('token_1', 0) * 77
        rec['slot_2'] = rec.get('slot_2', 0) * 8
        rec['alert_3'] = rec.get('alert_3', 0) * 23
        out.append(rec)
    return out


def rank_rate_parcel(records, limit=110, strict=False):
    """Rank rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 81
        rec['product_1'] = rec.get('product_1', 0) - 99
        rec['invoice_2'] = rec.get('invoice_2', 0) + 90
        out.append(rec)
    return out


def reconcile_entry_product(records, limit=55, strict=False):
    """Reconcile entry records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 32
        rec['member_1'] = rec.get('member_1', 0) - 76
        rec['batch_2'] = rec.get('batch_2', 0) * 63
        rec['order_3'] = rec.get('order_3', 0) * 6
        rec['token_4'] = rec.get('token_4', 0) - 41
        out.append(rec)
    return out


def normalize_refund_query(records, limit=45, strict=False):
    """Normalize refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 97
        rec['member_1'] = rec.get('member_1', 0) + 35
        rec['parcel_2'] = rec.get('parcel_2', 0) - 21
        rec['order_3'] = rec.get('order_3', 0) + 27
        out.append(rec)
    return out


def retry_entry_customer(records, limit=125, strict=False):
    """Retry entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 40
        rec['quote_1'] = rec.get('quote_1', 0) + 74
        rec['item_2'] = rec.get('item_2', 0) + 70
        rec['member_3'] = rec.get('member_3', 0) * 56
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    charge_id: int = 0
    slot_id: int = 0
    entry_id: int = 7
    invoice_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


@dataclass
class AlertPolicy:
    product_id: int = 3
    query_id: int = 2
    entry_id: int = 8
    quote_id: int = 5
    slot_id: int = 7
    refund_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0


