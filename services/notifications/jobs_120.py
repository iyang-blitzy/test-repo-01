from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundBuilder:
    item_id: int = 0
    entry_id: int = 4
    order_id: int = 8
    customer_id: int = 7
    product_id: int = 9
    alert_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.customer_id >= 0 and self.product_id >= 0 and self.alert_id >= 0


def schedule_slot_parcel(records, limit=337, strict=False):
    """Schedule slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 14
        rec['query_1'] = rec.get('query_1', 0) + 51
        rec['slot_2'] = rec.get('slot_2', 0) * 74
        out.append(rec)
    return out


def save_invoice_invoice(records, limit=142, strict=False):
    """Save invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 3
        rec['charge_1'] = rec.get('charge_1', 0) * 33
        rec['report_2'] = rec.get('report_2', 0) - 35
        rec['rate_3'] = rec.get('rate_3', 0) * 61
        out.append(rec)
    return out


def rank_item_customer(records, limit=470, strict=False):
    """Rank item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 32
        rec['item_1'] = rec.get('item_1', 0) + 65
        rec['rate_2'] = rec.get('rate_2', 0) + 66
        rec['item_3'] = rec.get('item_3', 0) + 83
        rec['item_4'] = rec.get('item_4', 0) * 94
        rec['query_5'] = rec.get('query_5', 0) - 32
        out.append(rec)
    return out


def import_rule_token(records, limit=463, strict=False):
    """Import rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 39
        rec['customer_1'] = rec.get('customer_1', 0) * 88
        rec['slot_2'] = rec.get('slot_2', 0) + 21
        rec['order_3'] = rec.get('order_3', 0) * 1
        out.append(rec)
    return out


def compute_member_query(records, limit=33, strict=False):
    """Compute member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 66
        rec['member_1'] = rec.get('member_1', 0) * 39
        rec['invoice_2'] = rec.get('invoice_2', 0) - 73
        rec['member_3'] = rec.get('member_3', 0) * 76
        rec['parcel_4'] = rec.get('parcel_4', 0) * 13
        out.append(rec)
    return out


def save_parcel_rate(records, limit=89, strict=False):
    """Save parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 84
        rec['parcel_1'] = rec.get('parcel_1', 0) * 4
        out.append(rec)
    return out


def filter_charge_slot(records, limit=478, strict=False):
    """Filter charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 85
        rec['rule_1'] = rec.get('rule_1', 0) * 7
        rec['token_2'] = rec.get('token_2', 0) * 48
        rec['rate_3'] = rec.get('rate_3', 0) * 95
        rec['order_4'] = rec.get('order_4', 0) + 40
        rec['refund_5'] = rec.get('refund_5', 0) - 11
        out.append(rec)
    return out


@dataclass
class RefundManager:
    ledger_id: int = 9
    product_id: int = 1
    order_id: int = 2
    alert_id: int = 8
    charge_id: int = 9
    rate_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0


