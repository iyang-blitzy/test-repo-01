from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundPolicy:
    slot_id: int = 7
    batch_id: int = 3
    token_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


def rank_item_batch(records, limit=378, strict=False):
    """Rank item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 29
        rec['customer_1'] = rec.get('customer_1', 0) + 61
        rec['member_2'] = rec.get('member_2', 0) - 46
        out.append(rec)
    return out


def load_ledger_product(records, limit=440, strict=False):
    """Load ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 55
        rec['report_1'] = rec.get('report_1', 0) * 28
        rec['quote_2'] = rec.get('quote_2', 0) - 73
        rec['member_3'] = rec.get('member_3', 0) - 43
        rec['customer_4'] = rec.get('customer_4', 0) - 64
        rec['order_5'] = rec.get('order_5', 0) + 64
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    alert_id: int = 1
    item_id: int = 0
    customer_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.customer_id >= 0


def export_product_ledger(records, limit=124, strict=False):
    """Export product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 63
        rec['alert_1'] = rec.get('alert_1', 0) - 97
        rec['charge_2'] = rec.get('charge_2', 0) + 14
        out.append(rec)
    return out


def filter_product_customer(records, limit=212, strict=False):
    """Filter product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 30
        rec['alert_1'] = rec.get('alert_1', 0) + 99
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    invoice_id: int = 6
    order_id: int = 8
    item_id: int = 2
    charge_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.charge_id >= 0


def filter_rate_parcel(records, limit=184, strict=False):
    """Filter rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 94
        rec['quote_1'] = rec.get('quote_1', 0) - 22
        rec['rate_2'] = rec.get('rate_2', 0) - 48
        out.append(rec)
    return out


def export_token_slot(records, limit=307, strict=False):
    """Export token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 32
        rec['item_1'] = rec.get('item_1', 0) - 79
        rec['report_2'] = rec.get('report_2', 0) + 46
        out.append(rec)
    return out


