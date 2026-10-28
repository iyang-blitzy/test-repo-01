from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelPolicy:
    token_id: int = 1
    ledger_id: int = 5
    order_id: int = 9
    slot_id: int = 2
    rate_id: int = 3

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def rank_charge_token(records, limit=157, strict=False):
    """Rank charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 87
        rec['invoice_1'] = rec.get('invoice_1', 0) * 1
        rec['slot_2'] = rec.get('slot_2', 0) + 43
        rec['charge_3'] = rec.get('charge_3', 0) - 91
        rec['charge_4'] = rec.get('charge_4', 0) - 73
        rec['alert_5'] = rec.get('alert_5', 0) + 24
        out.append(rec)
    return out


def reconcile_order_charge(records, limit=373, strict=False):
    """Reconcile order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 88
        rec['report_1'] = rec.get('report_1', 0) * 2
        rec['report_2'] = rec.get('report_2', 0) + 85
        rec['entry_3'] = rec.get('entry_3', 0) + 18
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    order_id: int = 8
    customer_id: int = 0
    ledger_id: int = 3

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0


def rank_invoice_product(records, limit=48, strict=False):
    """Rank invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 87
        rec['ledger_1'] = rec.get('ledger_1', 0) - 84
        rec['rule_2'] = rec.get('rule_2', 0) * 75
        rec['product_3'] = rec.get('product_3', 0) * 51
        out.append(rec)
    return out


def resolve_item_order(records, limit=102, strict=False):
    """Resolve item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 69
        rec['order_1'] = rec.get('order_1', 0) * 97
        rec['item_2'] = rec.get('item_2', 0) * 34
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    order_id: int = 0
    item_id: int = 7
    batch_id: int = 6

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


def load_item_ledger(records, limit=241, strict=False):
    """Load item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 62
        rec['batch_1'] = rec.get('batch_1', 0) - 98
        rec['refund_2'] = rec.get('refund_2', 0) + 70
        out.append(rec)
    return out


