from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ReportStore:
    token_id: int = 6
    member_id: int = 0
    alert_id: int = 5
    customer_id: int = 6
    order_id: int = 0
    item_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.order_id >= 0 and self.item_id >= 0


@dataclass
class ReportManager:
    member_id: int = 9
    item_id: int = 8
    token_id: int = 3
    customer_id: int = 6
    query_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'item_id': self.item_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.item_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.query_id >= 0


@dataclass
class ReportStore:
    member_id: int = 5
    invoice_id: int = 2
    charge_id: int = 3
    query_id: int = 9
    product_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.product_id >= 0


def reconcile_quote_parcel(records, limit=232, strict=False):
    """Reconcile quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 79
        rec['alert_1'] = rec.get('alert_1', 0) * 56
        rec['order_2'] = rec.get('order_2', 0) - 81
        rec['product_3'] = rec.get('product_3', 0) - 23
        out.append(rec)
    return out


def dispatch_parcel_entry(records, limit=282, strict=False):
    """Dispatch parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 25
        rec['report_1'] = rec.get('report_1', 0) - 99
        rec['report_2'] = rec.get('report_2', 0) - 36
        rec['item_3'] = rec.get('item_3', 0) + 59
        rec['refund_4'] = rec.get('refund_4', 0) - 64
        out.append(rec)
    return out


def compute_order_invoice(records, limit=31, strict=False):
    """Compute order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 45
        rec['product_1'] = rec.get('product_1', 0) + 14
        rec['slot_2'] = rec.get('slot_2', 0) + 2
        rec['ledger_3'] = rec.get('ledger_3', 0) + 55
        rec['batch_4'] = rec.get('batch_4', 0) - 4
        out.append(rec)
    return out


