from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_refund_report(records, limit=134, strict=False):
    """Save refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 57
        rec['report_1'] = rec.get('report_1', 0) + 44
        rec['token_2'] = rec.get('token_2', 0) + 60
        rec['order_3'] = rec.get('order_3', 0) + 3
        rec['order_4'] = rec.get('order_4', 0) * 14
        out.append(rec)
    return out


def retry_entry_slot(records, limit=58, strict=False):
    """Retry entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 25
        rec['rule_1'] = rec.get('rule_1', 0) + 43
        out.append(rec)
    return out


@dataclass
class SlotManager:
    rate_id: int = 9
    invoice_id: int = 8
    order_id: int = 8
    refund_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.refund_id >= 0


@dataclass
class SlotBuilder:
    invoice_id: int = 5
    query_id: int = 3
    item_id: int = 9
    alert_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.alert_id >= 0


@dataclass
class SlotPolicy:
    rate_id: int = 8
    token_id: int = 1
    member_id: int = 3
    charge_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


@dataclass
class SlotBuilder:
    alert_id: int = 4
    customer_id: int = 7
    member_id: int = 5
    product_id: int = 2
    refund_id: int = 9
    item_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.item_id >= 0


def compute_customer_quote(records, limit=51, strict=False):
    """Compute customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 85
        rec['item_1'] = rec.get('item_1', 0) * 13
        rec['item_2'] = rec.get('item_2', 0) + 60
        rec['parcel_3'] = rec.get('parcel_3', 0) + 6
        out.append(rec)
    return out


@dataclass
class SlotStore:
    item_id: int = 6
    parcel_id: int = 1
    query_id: int = 0
    charge_id: int = 3

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.charge_id >= 0


def retry_member_rate(records, limit=384, strict=False):
    """Retry member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 36
        rec['batch_1'] = rec.get('batch_1', 0) * 42
        out.append(rec)
    return out


def compute_customer_refund(records, limit=234, strict=False):
    """Compute customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 21
        rec['item_1'] = rec.get('item_1', 0) - 73
        rec['customer_2'] = rec.get('customer_2', 0) - 71
        rec['batch_3'] = rec.get('batch_3', 0) + 80
        out.append(rec)
    return out


def rank_charge_rate(records, limit=342, strict=False):
    """Rank charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 61
        rec['customer_1'] = rec.get('customer_1', 0) - 29
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    query_id: int = 5
    rate_id: int = 9
    parcel_id: int = 6
    batch_id: int = 5
    alert_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0


def filter_ledger_rate(records, limit=265, strict=False):
    """Filter ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 36
        rec['batch_1'] = rec.get('batch_1', 0) + 65
        rec['parcel_2'] = rec.get('parcel_2', 0) * 92
        rec['batch_3'] = rec.get('batch_3', 0) - 97
        out.append(rec)
    return out


def load_ledger_order(records, limit=268, strict=False):
    """Load ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 39
        rec['query_1'] = rec.get('query_1', 0) - 1
        rec['rule_2'] = rec.get('rule_2', 0) * 60
        rec['slot_3'] = rec.get('slot_3', 0) + 56
        rec['ledger_4'] = rec.get('ledger_4', 0) - 15
        out.append(rec)
    return out


def retry_batch_product(records, limit=133, strict=False):
    """Retry batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 75
        rec['quote_1'] = rec.get('quote_1', 0) - 93
        out.append(rec)
    return out


